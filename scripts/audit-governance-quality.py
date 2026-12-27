"""Run non-installing .NET builds and non-modifying analyzer verification.

Windows development/CI environment. Builds may create ignored obj/bin assets.
No app/test execution, database operation, packaging or source formatting.
"""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import subprocess
import sys


WARNING = re.compile(r'^\s*(?P<file>.*?)\s*(?:\((?P<line>\d+)(?:,\d+)*\))?\s*:\s*warning\s+(?P<id>[A-Za-z][A-Za-z0-9]+)\s*:\s*(?P<message>.*?)(?:\s+\[[^\]]+\.csproj\])?\s*$', re.M)


def relative(root, path):
    try:
        return Path(path).resolve().relative_to(root).as_posix()
    except (ValueError, OSError):
        # Do not persist personal machine paths in the baseline.
        return Path(path).name


def compiler_findings(text, root, project):
    result = []
    seen = set()
    for match in WARNING.finditer(text):
        path = relative(root, match['file']) if match['file'] else project
        item = {'kind': 'compiler', 'project': project, 'path': path, 'id': match['id'],
                'line': int(match['line'] or 0), 'message': match['message'].replace(str(root), '<repo>')}
        key = json.dumps(item, sort_keys=True)
        if key not in seen:
            seen.add(key)
            result.append(item)
    return result


def format_findings(data, root, project, kind):
    if not isinstance(data, list):
        raise ValueError('Invalid dotnet format report')
    result = []
    for file in data:
        for change in file['FileChanges']:
            result.append({'kind': kind, 'project': project, 'path': relative(root, file['FilePath']),
                           'id': change['DiagnosticId'], 'line': change['LineNumber'],
                           'message': change['FormatDescription'].replace(str(root), '<repo>')})
    return result


def compare(findings, exceptions):
    # Preserve multiplicity and exact project/path/id/line/message identity.
    key = lambda row: json.dumps(row, sort_keys=True)
    remaining_counts = Counter(key(row) for row in exceptions)
    result = []
    for row in findings:
        identity = key(row)
        if remaining_counts[identity]:
            remaining_counts[identity] -= 1
        else:
            result.append(row)
    return result


def run(root, command, log):
    result = subprocess.run(command, cwd=root, capture_output=True, text=True, errors='replace', timeout=600)
    # Keep command output in the explicitly selected local evidence directory.
    log.write_text(result.stdout + '\n' + result.stderr, encoding='utf-8')
    return result.returncode, result.stdout + '\n' + result.stderr


def audit(root, evidence):
    paths = subprocess.check_output(['git', 'ls-files', '-z', '*.csproj'], cwd=root).decode('utf-8').split('\0')
    projects = [p for p in paths if p.startswith(('src/', 'tests/'))]
    web = 'src/OrchidApp.Web/OrchidApp.Web.csproj'
    if web not in projects:
        raise ValueError('Web project not identified')
    projects.remove(web)
    projects.insert(0, web)
    findings = []
    executed = []
    for project in projects:
        name = Path(project).stem
        restore = ['dotnet', 'restore', project, '--no-dependencies']
        if project == web:
            restore.append('--locked-mode')
        rc, restore_text = run(root, restore, evidence / (name + '-restore.log'))
        if rc:
            raise RuntimeError('Restore failed: ' + project)
        for row in compiler_findings(restore_text, root, project):
            findings.append(dict(row, kind='restore'))
        rc, text = run(root, ['dotnet', 'build', project, '--configuration', 'Release', '--no-restore',
                              '--no-dependencies', '--no-incremental', '-p:SkipLauncherPackageContent=true',
                              '--verbosity', 'minimal'], evidence / (name + '-build.log'))
        if rc:
            raise RuntimeError('Build failed: ' + project)
        build_rows = compiler_findings(text, root, project)
        counts = re.findall(r'^\s*(\d+) Warning\(s\)', text, re.M)
        if not counts or len(build_rows) < int(counts[-1]):
            raise ValueError('Compiler warning summary and parsed diagnostics disagree: ' + project)
        findings.extend(build_rows)
        executed.append({'project': project, 'operation': 'build'})
        print('Build passed:', project, flush=True)
    # Proportionate analyzer/code-style checks apply to first-party app projects;
    # all test projects are covered by the compiler checks above.
    for project in (web, 'src/OrchidApp.Launcher/OrchidApp.Launcher.csproj'):
        name = Path(project).stem
        for kind in ('analyzers', 'style'):
            folder = evidence / (name + '-' + kind)
            folder.mkdir()
            rc, _ = run(root, ['dotnet', 'format', kind, project, '--verify-no-changes', '--severity', 'warn',
                               '--no-restore', '--report', str(folder)], folder / 'command.log')
            report = folder / 'format-report.json'
            if rc not in (0, 2) or not report.is_file():
                raise RuntimeError('Analyzer verification blocked: ' + project + ' ' + kind)
            rows = format_findings(json.loads(report.read_text(encoding='utf-8-sig')), root, project, kind) if report.is_file() else []
            if bool(rows) != (rc != 0):
                raise ValueError('Analyzer result disagrees with exit status: ' + project + ' ' + kind)
            findings.extend(rows)
            executed.append({'project': project, 'operation': kind})
            print('Analyzer verification:', project, kind, '| findings:', len(rows), flush=True)
    return executed, findings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, default=Path.cwd())
    parser.add_argument('--evidence', type=Path, required=True)
    parser.add_argument('--approved-baseline', type=Path)
    args = parser.parse_args()
    root = args.repo.resolve()
    evidence = args.evidence.resolve()
    evidence.mkdir(parents=True, exist_ok=False)
    try:
        executed, findings = audit(root, evidence)
        exceptions = []
        if args.approved_baseline:
            baseline = json.loads(args.approved_baseline.read_text(encoding='utf-8-sig'))
            if baseline.get('format') != 1 or not baseline.get('owner_approval'):
                raise ValueError('Unapproved quality baseline')
            exceptions = baseline['exceptions']
        unmatched = compare(findings, exceptions)
        report = {'check': 'CHK-07', 'status': 'failed' if unmatched else 'passed',
                  'executed': executed, 'findings': findings, 'unapproved': unmatched}
    except (OSError, ValueError, RuntimeError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        report = {'check': 'CHK-07', 'status': 'blocked', 'error_type': type(exc).__name__}
        if isinstance(exc, RuntimeError):
            report['reason'] = str(exc)
    (evidence / 'result.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print('CHK-07:', report['status'], '| findings:', len(report.get('findings', [])),
          '| unapproved:', len(report.get('unapproved', [])))
    if report.get('reason'):
        print(report['reason'])
    return {'passed': 0, 'failed': 1, 'blocked': 2}[report['status']]


if __name__ == '__main__':
    sys.exit(main())
