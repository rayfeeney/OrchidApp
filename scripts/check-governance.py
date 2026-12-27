"""Read-only governance checks against a Git revision, not the working tree.

The first increment covers structural checks. Security scanners, contribution
evidence, diagnostic baselines and existing integration gates are separate
increments. No database, private .env, or installed application is accessed.
"""
import argparse
from collections import Counter
from datetime import datetime
import hashlib
import json
from pathlib import Path, PurePosixPath
import posixpath
import re
import subprocess
import sys
import tempfile
import unicodedata
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET


CHECKS = ('CHK-01', 'CHK-02', 'CHK-03', 'CHK-04', 'CHK-05', 'CHK-06', 'CHK-07',
          'CHK-08', 'CHK-11', 'CHK-12', 'CHK-13')
REQUIRED_OWNERS = ('AGENTS.md', 'CONTRIBUTING.md', 'docs/index.md',
                   'docs/documentation-map.md', 'docs/current-state.md',
                   'docs/testing-evidence.md', 'docs/architecture.md',
                   'docs/maintenance/development-governance-programme.md')
# Destination alternatives consume one non-parenthesis character or one balanced pair.
# Do not nest a variable-length character run inside the repeated alternatives.
LINK = re.compile(r'!?\[((?:[^\[\]]|\[[^\]]*\])*)\]\(\s*(<[^>\n]+>|(?:[^\s()]|\([^()]*\))+)(?:\s+["\'][^\n]*?["\'])?\s*\)')
DEFINITION = re.compile(r'^ {0,3}\[([^\]]+)\]:\s*(<[^>]+>|\S+)', re.M)
REFERENCE = re.compile(r'!?\[([^\]\n]+)\]\[([^\]\n]*)\]')
MIGRATIONS = 'database/migrations/'
PR_FIELDS = (
    'Issue / work package / programme', 'Classification (minor / standard / significant)',
    'Approved scope, exclusions and source baseline',
    'Acceptance criteria and traceable results (or linked work record)',
    'Existing implementations and authoritative contracts reviewed',
    'Reuse, affected platforms, dependencies, configuration, database and recovery impacts (or reasons not applicable)',
    'Material decision references and owner approval (or none, with reason)',
    'Summary of changes', 'Documentation impact assessment (path, disposition, reason or evidence for each affected authority)',
    'Release/operational impacts and any approved deferrals or exceptions',
    'Actual commands, revision, environment and results (link evidence)',
    'Failed, blocked, not executed or not applicable checks and reasons',
    'Independent review for significant work', 'Owner acceptance reference and accepted limitations (record before merge)',
)
DISPOSITION = re.compile(r'^\s*[-*]\s*`?([^`|\n]+?)`?\s*\|\s*(Updated|Reviewed - unaffected|Approved deferral|Superseded)\s*\|\s*(\S.*)$', re.M)


class Tree:
    def __init__(self, root, revision):
        self.root = root
        self.revision = subprocess.check_output(
            ['git', 'rev-parse', '--verify', '--end-of-options', revision + '^{commit}'], cwd=root,
            text=True).strip()
        listing = subprocess.check_output(['git', 'ls-tree', '-rz', '--full-tree', self.revision], cwd=root)
        self.entries = {}
        for entry in listing.split(b'\0'):
            if entry:
                meta, path = entry.split(b'\t', 1)
                mode, kind, oid = meta.decode('ascii').split()
                self.entries[path.decode('utf-8')] = (mode, kind, oid)
        self.reader = subprocess.Popen(['git', 'cat-file', '--batch'], cwd=root,
                                       stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        self.cache = {}

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.reader.stdin.close()
        self.reader.stdout.close()
        if self.reader.wait():
            raise RuntimeError('Git blob reader failed')

    def read(self, path):
        if path not in self.cache:
            mode, kind, oid = self.entries[path]
            if kind != 'blob' or mode not in ('100644', '100755'):
                raise ValueError('Not a regular tracked file: ' + path)
            self.reader.stdin.write((oid + '\n').encode('ascii'))
            self.reader.stdin.flush()
            header = self.reader.stdout.readline().decode('ascii').split()
            if len(header) != 3 or header[:2] != [oid, 'blob']:
                raise RuntimeError('Could not read tracked blob: ' + path)
            data = self.reader.stdout.read(int(header[2]))
            if len(data) != int(header[2]) or self.reader.stdout.read(1) != b'\n':
                raise RuntimeError('Truncated tracked blob: ' + path)
            self.cache[path] = data
        return self.cache[path]

    def text(self, path):
        return self.read(path).decode('utf-8-sig')


def prohibited(path):
    p = path.lower()
    parts = p.split('/')
    name = parts[-1]
    if p.startswith(('app/data/', 'app/backups/', 'app/runtime/')):
        return parts[1]
    if name != '.env.example' and (name == '.env' or name.startswith('.env.')):
        return 'private-configuration'
    if (name in ('launcher-settings.json', 'appsettings.production.json') or
            re.fullmatch(r'appsettings\..*\.local\.json', name)):
        return 'private-configuration'
    if p.startswith('src/orchidapp.web/wwwroot/uploads/plants/'):
        return 'uploads'
    if not p.startswith('src/orchidapp.web/wwwroot/lib/bootstrap/dist/') and any(
            part in ('bin', 'obj', 'dist', 'node_modules', '__pycache__', '.venv', '.vs',
                     '.runtime-downloads', 'artifacts') for part in parts[:-1]):
        return 'local-artifact'
    if name.endswith(('.log', '.pyc', '.pfx', '.p12', '.key')) or name in ('thumbs.db', '.ds_store'):
        return 'local-or-private-file'
    return None


def governed_markdown(path):
    return (not prohibited(path) and path.lower().endswith('.md') and
            (path.startswith(('docs/', 'tests/', '.github/')) or '/' not in path) and
            (not path.startswith('docs/history/') or path == 'docs/history/index.md'))


def markdown_content(text):
    """Exclude fenced code and HTML comments; preserve line counts."""
    text = re.sub(r'<!--.*?-->', lambda m: '\n' * m.group().count('\n'), text, flags=re.S)
    out = []
    fence = None
    for line in text.splitlines():
        match = re.match(r'^ {0,3}(`{3,}|~{3,})(.*)$', line)
        if fence:
            if match and match[1][0] == fence[0] and len(match[1]) >= len(fence) and not match[2].strip():
                fence = None
            out.append('')
        elif match:
            fence = match[1]
            out.append('')
        else:
            out.append(line)
    return '\n'.join(out)


def heading_slug(value):
    value = re.sub(r'\[([^]]+)\]\([^)]*\)', r'\1', value)
    value = re.sub(r'<[^>]+>', '', value).strip().lower()
    return ''.join('-' if c == ' ' else c for c in value
                   if c in ' -_' or unicodedata.category(c)[0] in 'LMN')


def anchors(text):
    text = markdown_content(text)
    result = set(re.findall(r'<(?:a|[a-z][a-z0-9]*)\b[^>]*\b(?:id|name)=["\']([^"\']+)["\']', text, re.I))
    headings = []
    lines = text.splitlines()
    for i, line in enumerate(lines):
        match = re.match(r'^ {0,3}#{1,6}\s+(.*?)\s*#*\s*$', line)
        if match:
            headings.append(match[1])
        elif i and re.fullmatch(r' {0,3}(?:=+|-+)\s*', line) and lines[i-1].strip():
            headings.append(lines[i-1].strip())
    used = set()
    for title in headings:
        base = heading_slug(title)
        slug = base
        i = 1
        while slug in used:
            slug = f'{base}-{i}'
            i += 1
        used.add(slug)
    return result | used


def markdown_links(text):
    text = markdown_content(text)
    # Inline code examples are not navigation. Remove only the inline spans.
    text = re.sub(r'(`+).*?\1', lambda m: ' ' * len(m.group()), text)
    definitions = {m[1].casefold(): m[2] for m in DEFINITION.finditer(text)}
    for m in LINK.finditer(text):
        yield m[2], text.count('\n', 0, m.start()) + 1
    for m in DEFINITION.finditer(text):
        yield m[2], text.count('\n', 0, m.start()) + 1
    for m in REFERENCE.finditer(text):
        name = (m[2] or m[1]).casefold()
        if name not in definitions:
            yield None, text.count('\n', 0, m.start()) + 1


def resolve_link(path, target):
    if target is None:
        return None, None, 'undefined-reference'
    target = target.strip('<>')
    try:
        parsed = urlsplit(target)
    except ValueError:
        return None, None, 'invalid-link'
    if parsed.scheme or parsed.netloc:
        return None, None, None
    rel = unquote(parsed.path)
    dst = path if not rel else posixpath.normpath(rel.lstrip('/') if rel.startswith('/') else posixpath.join(posixpath.dirname(path), rel))
    if dst == '..' or dst.startswith('../'):
        return dst, None, 'outside-repository'
    return dst, unquote(parsed.fragment), None


def docs_findings(tree):
    directory_names = {str(parent) for p in tree.entries for parent in PurePosixPath(p).parents}
    for path in sorted(tree.entries):
        if not governed_markdown(path):
            continue
        for target, line in markdown_links(tree.text(path)):
            dst, frag, error = resolve_link(path, target)
            if error:
                yield path, error, line, target or ''
            elif dst is None:
                continue
            elif dst not in tree.entries and dst not in directory_names:
                yield path, 'missing-target', line, target
            elif frag and dst in tree.entries and dst.lower().endswith('.md') and frag not in anchors(tree.text(dst)):
                yield path, 'missing-anchor', line, target


def xml_values(tree, path, key):
    return [(node.text or '').strip() for node in ET.fromstring(tree.text(path)).iter(key)]


def changed_paths(base, tree):
    return {p for p in base.entries.keys() | tree.entries.keys()
            if base.entries.get(p) != tree.entries.get(p)}


def migration_findings(base, tree):
    old = {p: v for p, v in base.entries.items() if p.startswith(MIGRATIONS) and p.endswith('.sql')}
    new = {p: v for p, v in tree.entries.items() if p.startswith(MIGRATIONS) and p.endswith('.sql')}
    for path, identity in old.items():
        if new.get(path) != identity:
            yield {'path': path, 'reason': 'existing migration changed or removed'}
    latest = max((PurePosixPath(p).name[:12] for p in old), default='000000000000')
    used = {PurePosixPath(p).name[:12] for p in old}
    for path in sorted(new.keys() - old.keys()):
        name = PurePosixPath(path).name
        match = re.fullmatch(r'(\d{12})_[A-Za-z0-9_]+\.sql', name)
        if match:
            try:
                datetime.strptime(match[1], '%Y%m%d%H%M')
            except ValueError:
                match = None
        if not match or match[1] <= latest or match[1] in used:
            yield {'path': path, 'reason': 'new migration must use a unique timestamp after existing history'}
        if match:
            used.add(match[1])


def route_subjects(changed):
    subjects = set()
    for p in changed:
        if (p.startswith('.github/') or p in ('AGENTS.md', 'CONTRIBUTING.md', 'docs/documentation-map.md') or
                p.startswith(('scripts/check-governance', 'scripts/audit-governance', 'scripts/prepare-governance',
                              'tests/Governance.Checks/', 'docs/maintenance/development-governance'))):
            subjects.update(('Governance / contribution / GitHub configuration', 'Tests, fixtures, CI and acceptance tooling'))
        elif p.startswith('tests/') or p == 'scripts/run-feature-checks.py':
            subjects.add('Tests, fixtures, CI and acceptance tooling')
        elif p.startswith('database/'):
            subjects.add('Database scripts, schema, migrations, EF Core and SQL operations')
        elif p.startswith(('src/OrchidApp.Launcher/', 'installer/', 'scripts/package-windows', 'scripts/build-windows-installer')):
            subjects.add('Launcher, Windows packaging and installer')
        elif p.startswith(('infrastructure/', 'scripts/package-linux', 'scripts/package-nightly', 'scripts/package-standby')):
            subjects.add('Linux deployment, infrastructure, backup and standby')
            if 'environment-importer' in p:
                subjects.add('Monitoring / environment importer')
        elif p.startswith('src/OrchidApp.Web/'):
            subjects.add('Web services, Razor pages/components and static UI')
            if any(part in ('Data', 'Models', 'Migrations') for part in PurePosixPath(p).parts):
                subjects.add('Database scripts, schema, migrations, EF Core and SQL operations')
        if (p.startswith('scripts/DevSetup/') or p.endswith(('.csproj', '.props', '.targets', 'packages.lock.json')) or
                p in ('global.json', 'scripts/windows-mariadb-runtime.ps1', 'scripts/restore-windows-runtime.ps1') or
                PurePosixPath(p).name.startswith('appsettings')):
            subjects.add('Dependencies, project files, runtime tools, settings and development scripts')
        if p in ('Directory.Build.props', 'RELEASE_NOTES.md'):
            subjects.add('Release version, package or operational workflow')
    return subjects


def required_dispositions(tree, changed):
    """Read the authoritative routing table, rather than duplicating owners."""
    result = {p for p in changed if p.lower().endswith(('.md', '.docx')) and not prohibited(p)}
    subjects = route_subjects(changed)
    map_path = 'docs/documentation-map.md'
    rows = {}
    for line in markdown_content(tree.text(map_path)).splitlines():
        cells = line.strip().strip('|').split('|')
        if len(cells) == 2:
            rows[cells[0].strip()] = cells[1]
    for subject in subjects:
        if subject not in rows:
            raise ValueError('Routing subject missing in documentation map: ' + subject)
        for target, _ in markdown_links(rows[subject]):
            dst, _, error = resolve_link(map_path, target)
            if dst and not error:
                result.add(dst)
        if subject == 'Governance / contribution / GitHub configuration':
            result.add(map_path)
    return result


def contribution_findings(body, required, changed, tree):
    fields = {}
    for field in PR_FIELDS:
        match = re.search(r'^- ' + re.escape(field) + r':([^\n]*)(?=\n|$)', body, re.M)
        fields[field] = match[1].strip() if match else ''
    for field, value in fields.items():
        if not value or value.lower() in ('todo', 'tbd', 'n/a', 'none', '-', 'pending'):
            yield 'CHK-13', {'path': '.github/pull_request_template.md', 'reason': 'required PR field missing or placeholder', 'field': field}
    classification = fields[PR_FIELDS[1]].lower()
    if classification not in ('minor', 'standard', 'significant'):
        yield 'CHK-13', {'path': '.github/pull_request_template.md', 'reason': 'invalid classification'}
    dispositions = {}
    for path, disposition, reason in DISPOSITION.findall(body):
        path = path.strip().rstrip('/')
        if path in dispositions:
            yield 'CHK-05', {'path': path, 'reason': 'duplicate documentation disposition'}
        dispositions[path] = disposition
        if len(reason.strip()) < 5 or reason.strip().lower() in ('not applicable', 'no change', 'unchanged'):
            yield 'CHK-05', {'path': path, 'reason': 'specific rationale or evidence required'}
        changed_path = path in changed or any(p.startswith(path + '/') for p in changed)
        if disposition == 'Updated' and not changed_path:
            yield 'CHK-05', {'path': path, 'reason': 'claimed updated but absent from changed paths'}
        if disposition in ('Reviewed - unaffected', 'Approved deferral') and changed_path:
            yield 'CHK-05', {'path': path, 'reason': 'changed path cannot be recorded as unaffected or deferred'}
        if path not in tree.entries and path not in changed and not any(p.startswith(path + '/') for p in tree.entries):
            yield 'CHK-05', {'path': path, 'reason': 'disposition path not identified in repository'}
    for path in sorted(required - dispositions.keys()):
        yield 'CHK-05', {'path': path, 'reason': 'required documentation disposition missing'}


def baseline_key(check, row):
    """Exact violation identity; diagnostic line shifts do not erase counts."""
    keep = dict(row)
    if check == 'CHK-03':
        keep.pop('line', None)
    return json.dumps(keep, sort_keys=True, ensure_ascii=False)


def compare_baseline(findings, approved):
    """Only supported, owner-approved individual exceptions can be matched.

    Security, syntax, migrations and PR evidence are never silently waived here.
    """
    permitted = ('CHK-02', 'CHK-03', 'CHK-11')
    remaining = {check: list(rows) for check, rows in findings.items()}
    for check, rows in approved.items():
        if check not in permitted:
            raise ValueError('Unsupported exception class: ' + check)
        count = Counter(baseline_key(check, row) for row in rows)
        for row in list(remaining[check]):
            key = baseline_key(check, row)
            if count[key]:
                remaining[check].remove(row)
                count[key] -= 1
        for key, unused in count.items():
            if unused:
                remaining[check].append({'path': json.loads(key)['path'],
                                         'reason': 'stale baseline exception; remove it in the same change'})
    return remaining


def inspect(tree, bash, pwsh):
    findings = {check: [] for check in CHECKS}
    metrics = {}

    def add(check, path, reason, **details):
        findings[check].append({'path': path, 'reason': reason, **details})

    sdk = json.loads(tree.text('global.json'))['sdk']
    if (not re.fullmatch(r'8\.0\.\d+', sdk['version']) or sdk.get('allowPrerelease') is not False or
            sdk.get('rollForward') not in ('disable', 'patch', 'feature', 'latestPatch', 'latestFeature')):
        add('CHK-01', 'global.json', 'SDK policy differs from .NET 8')
    for path in sorted(tree.entries):
        if path.endswith('.csproj') and not prohibited(path):
            targets = xml_values(tree, path, 'TargetFramework') + [x for s in xml_values(tree, path, 'TargetFrameworks') for x in s.split(';')]
            if not targets or any(not re.fullmatch(r'net8\.0(?:-windows(?:[0-9.]+)?)?', s) for s in targets):
                add('CHK-01', path, 'non-.NET 8 or missing target framework')
    targets = tree.text('Directory.Build.targets')
    if 'RequireNet8Target' not in targets or "'$(TargetFrameworkVersion)' != 'v8.0'" not in targets:
        add('CHK-01', 'Directory.Build.targets', 'central .NET 8 guard not identified')
    for path in sorted(tree.entries):
        if path.startswith('.github/workflows/') and path.endswith(('.yml', '.yaml')):
            for sdk_version in re.findall(r'^\s*dotnet-version:\s*[\'\"]?([^\s\'\"#]+)', tree.text(path), re.M):
                if not re.fullmatch(r'8\.0\.(?:x|\d+)', sdk_version):
                    add('CHK-01', path, 'workflow SDK not .NET 8')

    web = 'src/OrchidApp.Web/OrchidApp.Web.csproj'
    project = ET.fromstring(tree.text(web))
    lock = json.loads(tree.text('src/OrchidApp.Web/packages.lock.json'))['dependencies']['net8.0']
    declared = {n.attrib['Include']: n.attrib.get('Version', '') for n in project.iter('PackageReference')}
    locked = {k: v for k, v in lock.items() if v.get('type') == 'Direct'}
    if set(declared) != set(locked) or any(locked.get(k, {}).get('resolved') != v for k, v in declared.items()):
        add('CHK-02', web, 'direct dependency declarations and lock resolution differ')
    if xml_values(tree, web, 'RestorePackagesWithLockFile') != ['true']:
        add('CHK-02', web, 'web lockfile policy missing')
    for name in ('MySqlConnector',):
        expected = declared.get(name)
        for n in ET.fromstring(tree.text('src/OrchidApp.Launcher/OrchidApp.Launcher.csproj')).iter('PackageReference'):
            if n.attrib.get('Include') == name and n.attrib.get('Version') != expected:
                add('CHK-02', 'src/OrchidApp.Launcher/OrchidApp.Launcher.csproj', 'shared dependency differs: ' + name)
    for name in ('Pomelo.EntityFrameworkCore.MySql', 'Microsoft.EntityFrameworkCore.Relational'):
        if not declared.get(name, '').startswith('8.'):
            add('CHK-02', web, 'unsupported EF/Pomelo major: ' + name)
    runtime = 'scripts/windows-mariadb-runtime.ps1'
    match = re.search(r"\$WindowsMariaDbVersion\s*=\s*'([^']+)'", tree.text(runtime))
    if not match or not re.fullmatch(r'11\.8\.\d+', match[1]):
        add('CHK-02', runtime, 'Windows runtime not MariaDB 11.8')
    else:
        for image in re.findall(r'^\s*image:\s*mariadb:([^\s#]+)', tree.text('.github/workflows/ci.yml'), re.M):
            if image != match[1]:
                add('CHK-02', '.github/workflows/ci.yml', 'current MariaDB CI service differs from approved runtime')
    # Explicit current development entry points, not historical/adoption fixtures.
    for p in ('scripts/DevSetup/setup.ps1', 'database/scripts/Schema-Baseline.ps1'):
        for line in tree.text(p).splitlines():
            if re.search(r'10(?:\\?\.)11', line) and ('-notmatch' in line or 'fallback' in line.lower()):
                add('CHK-02', p, 'obsolete MariaDB development version guard or fallback',
                    identity=hashlib.sha256(line.strip().encode()).hexdigest())
    for path, reason, line, target in docs_findings(tree):
        add('CHK-03', path, reason, line=line, target=target)
    for owner in REQUIRED_OWNERS:
        if owner not in tree.entries:
            add('CHK-04', owner, 'required owner absent')
    map_path = 'docs/documentation-map.md'
    if map_path in tree.entries:
        map_targets = {resolve_link(map_path, target)[0] for target, _ in markdown_links(tree.text(map_path))}
        for owner in REQUIRED_OWNERS:
            if owner not in (map_path,) and owner not in map_targets:
                add('CHK-04', map_path, 'required owner not referenced', owner=owner)
    props = 'Directory.Build.props'
    values = {k: xml_values(tree, props, k) for k in ('Version', 'AssemblyVersion', 'FileVersion', 'InformationalVersion')}
    version = values['Version'][0] if len(values['Version']) == 1 else ''
    if (not re.fullmatch(r'\d+\.\d+\.\d+', version) or values['AssemblyVersion'] != [version + '.0'] or
            len(values['FileVersion']) != 1 or not re.fullmatch(re.escape(version) + r'\.\d+', values['FileVersion'][0]) or
            len(values['InformationalVersion']) != 1 or not re.fullmatch(re.escape(version) + r'(?:\+[^\s]+)?', values['InformationalVersion'][0])):
        add('CHK-06', props, 'central version values inconsistent')
    release = re.search(r'^## OrchidApp v(\d+\.\d+\.\d+)\b', tree.text('RELEASE_NOTES.md'), re.M)
    if not release or release[1] != version:
        add('CHK-06', 'RELEASE_NOTES.md', 'latest named release does not match central version')
    if ('/DMyAppVersion=$appVersion' not in tree.text('scripts/build-windows-installer.ps1') or
            'AppVersion={#MyAppVersion}' not in tree.text('installer/windows/OrchidApp.iss')):
        add('CHK-06', 'installer/windows/OrchidApp.iss', 'installer version derivation not identified')

    hook = tree.text('.githooks/pre-commit')
    if not all(x in hook for x in ('scripts/DevSetup/export-schema.ps1', 'git add database/schema database/checksums', 'exit 1')):
        add('CHK-12', '.githooks/pre-commit', 'existing schema export/staging guard not identified')
    ci = tree.text('.github/workflows/ci.yml')
    for step in ('Check schema-only seeded creation and future upgrade', 'Check migration execution and failed-DDL handling',
                 'Run schema export', 'Detect drift', 'Schema validation passed'):
        if not re.search(r'^\s*- name: ' + re.escape(step) + r'\s*$', ci, re.M):
            add('CHK-12', '.github/workflows/ci.yml', 'existing schema CI step not identified', step=step)

    script_paths = [p for p in sorted(tree.entries) if not prohibited(p) and
                    (p.endswith(('.py', '.ps1', '.sh')) or p == '.githooks/pre-commit')]
    metrics['syntax_files'] = dict(Counter(Path(p).suffix or 'hook' for p in script_paths))
    with tempfile.TemporaryDirectory(prefix='orchid-governance-') as tmp:
        tmp = Path(tmp)
        ps_files = {}
        for i, path in enumerate(script_paths):
            if path.endswith('.py'):
                try:
                    compile(tree.read(path), path, 'exec')
                except (SyntaxError, ValueError) as exc:
                    add('CHK-08', path, 'Python syntax', line=getattr(exc, 'lineno', None))
            else:
                local = tmp / (str(i) + ('.ps1' if path.endswith('.ps1') else '.sh'))
                local.write_bytes(tree.read(path))
                if path.endswith('.ps1'):
                    ps_files[str(local)] = path
                else:
                    result = subprocess.run([bash, '-n', str(local)], capture_output=True, timeout=30)
                    if result.returncode == 2:
                        add('CHK-08', path, 'Bash reported syntax error', exit_code=result.returncode)
                    elif result.returncode:
                        add('CHK-08', path, 'Bash parser execution blocked', exit_code=result.returncode)
        listing = tmp / 'ps.json'
        listing.write_text(json.dumps(list(ps_files)), encoding='utf-8')
        parser = tmp / 'parse.ps1'
        parser.write_text('param([string]$List)\n$ErrorActionPreference="Stop"\n'
                          'foreach ($file in (Get-Content -LiteralPath $List -Raw | ConvertFrom-Json)) {\n'
                          '  $tokens=$null; $errors=$null\n'
                          '  [void][System.Management.Automation.Language.Parser]::ParseFile($file,[ref]$tokens,[ref]$errors)\n'
                          '  foreach ($errorItem in $errors) { [pscustomobject]@{file=$file;line=$errorItem.Extent.StartLineNumber} | ConvertTo-Json -Compress }\n}\n', encoding='utf-8')
        output = subprocess.run([pwsh, '-NoProfile', '-NonInteractive', '-File', str(parser), '-List', str(listing)],
                                capture_output=True, text=True, timeout=120)
        if output.returncode:
            raise RuntimeError('PowerShell syntax parser failed to run')
        for line in output.stdout.splitlines():
            item = json.loads(line)
            add('CHK-08', ps_files[item['file']], 'PowerShell syntax', line=item['line'])
    for path, (mode, kind, oid) in sorted(tree.entries.items()):
        reason = prohibited(path)
        if reason:
            # Do not open these files. Git's object identity detects content changes.
            add('CHK-11', path, reason, mode=mode, object=oid)
        elif kind != 'blob' or mode not in ('100644', '100755'):
            add('CHK-11', path, 'non-regular tracked object', mode=mode, object=oid)
    metrics['prohibited_categories'] = dict(Counter(x['reason'] for x in findings['CHK-11']))
    metrics['markdown_documents'] = sum(governed_markdown(p) for p in tree.entries)
    return findings, metrics


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, default=Path.cwd())
    parser.add_argument('--revision', default='HEAD')
    parser.add_argument('--bash', default='bash')
    parser.add_argument('--pwsh', default='pwsh')
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--base', help='comparison commit for migration and change-quality checks')
    parser.add_argument('--pr-body', type=Path, help='PR body from an event or an explicit local fixture')
    parser.add_argument('--approved-baseline', type=Path, help='explicit owner-approved exception record')
    args = parser.parse_args()
    if args.pr_body and not args.base:
        parser.error('--pr-body requires --base')
    skipped = {'CHK-09': 'dependency scanner integration pending', 'CHK-10': 'secret scanner integration pending'}
    partial = {'CHK-02': 'static pin/lock/runtime policy checks; actual package/runtime tests remain in existing CI',
               'CHK-07': 'Git whitespace check only; compiler and analyzer integration pending',
               'CHK-12': 'migration history guard only; existing schema and checksum CI remains mandatory'}
    with Tree(args.repo.resolve(), args.revision) as tree:
        findings, metrics = inspect(tree, args.bash, args.pwsh)
        base_sha = None
        if args.base:
            with Tree(args.repo.resolve(), args.base) as base:
                base_sha = base.revision
                paths = changed_paths(base, tree)
                findings['CHK-12'] += list(migration_findings(base, tree))
                result = subprocess.run(['git', 'diff', '--check', base_sha, tree.revision], cwd=tree.root,
                                        capture_output=True, text=True)
                if result.returncode:
                    findings['CHK-07'].append({'path': 'Git diff', 'reason': 'whitespace check failed', 'exit_code': result.returncode})
                if args.pr_body:
                    required = required_dispositions(tree, paths)
                    metrics['required_document_dispositions'] = sorted(required)
                    for check, row in contribution_findings(args.pr_body.read_text(encoding='utf-8-sig'), required, paths, tree):
                        findings[check].append(row)
                else:
                    skipped.update({'CHK-05': 'no PR supplied', 'CHK-13': 'no PR supplied'})
        else:
            skipped.update({check: 'no comparison base supplied' for check in ('CHK-05', 'CHK-07', 'CHK-12', 'CHK-13')})
        unapproved = findings
        if args.approved_baseline:
            accepted = json.loads(args.approved_baseline.read_text(encoding='utf-8-sig'))
            if not accepted.get('owner_approval') or accepted.get('format') != 1:
                raise ValueError('Approved exception record missing format or owner approval')
            unapproved = compare_baseline(findings, accepted['exceptions'])
        report = {'format': 1, 'revision': tree.revision, 'base': base_sha, 'checks': findings,
                  'unapproved': {k: len(v) for k, v in unapproved.items()}, 'metrics': metrics,
                  'not_executed': skipped, 'partial': partial,
                  'mode': 'candidate inventory; no approval implied by inventory'}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    for check, rows in findings.items():
        if check in skipped:
            print(f'{check}: NOT EXECUTED ({skipped[check]})')
        else:
            print(f'{check}: {len(rows)} findings, {len(unapproved[check])} unapproved'
                  + (' (partial)' if check in partial else ''))
    return 1 if any(unapproved.values()) else 0


if __name__ == '__main__':
    sys.exit(main())
