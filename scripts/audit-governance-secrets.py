"""Scan committed history with pinned Gitleaks; output only finding metadata.

No working-directory scan, private configuration, raw secret report or
scanner allowlist is used. Existing decisions match explicit fingerprints.
The scanner is not a comprehensive binary/archive or credential validity audit.
"""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile


VERSION = '8.30.1'
FIELDS = ('rule', 'path', 'line', 'commit', 'fingerprint')
TEMPLATE = '{{range .}}{{.RuleID}}{{"\\t"}}{{.File}}{{"\\t"}}{{.StartLine}}{{"\\t"}}{{.Commit}}{{"\\t"}}{{.Fingerprint}}{{"\\n"}}{{end}}'


def parse_metadata(data):
    result = []
    for line in data.splitlines():
        fields = line.split('\t')
        if (len(fields) != len(FIELDS) or not all(fields) or not fields[2].isdigit() or
                not re.fullmatch(r'[0-9a-f]{40,64}', fields[3])):
            raise ValueError('Invalid metadata-only scanner report')
        result.append(dict(zip(FIELDS, fields)))
    return result


def compare(findings, exceptions):
    def identity(row):
        return tuple(row[field] for field in FIELDS)
    approved = Counter(identity(row) for row in exceptions)
    remaining = []
    for row in findings:
        key = identity(row)
        if approved[key]:
            approved[key] -= 1
        else:
            remaining.append(row)
    return remaining


def git_text(root, *args):
    return subprocess.check_output(['git', *args], cwd=root, text=True).strip()


def expected_coverage(root, revision):
    # Count commits that contain text additions, not merge-only/deletion-only commits.
    report = git_text(root, 'log', '--format=commit:%H', '--numstat', '--full-history',
                      '--diff-merges=first-parent', '--no-ext-diff', '--no-textconv', revision)
    with_additions = 0
    active = False
    for line in report.splitlines():
        if line.startswith('commit:'):
            with_additions += int(active)
            active = False
        elif re.match(r'^[1-9][0-9]*\t[0-9]+\t', line):
            active = True
    return with_additions + int(active)


def scan(root, executable, revision):
    revision = git_text(root, 'rev-parse', '--verify', '--end-of-options', revision + '^{commit}')
    if git_text(root, 'rev-parse', '--is-shallow-repository') != 'false':
        raise ValueError('Full history is required')
    version = subprocess.check_output([executable, 'version'], text=True).strip()
    if version != VERSION:
        raise ValueError('Unapproved scanner version')
    total = int(git_text(root, 'rev-list', '--count', revision))
    minimum = expected_coverage(root, revision)
    with tempfile.TemporaryDirectory(prefix='orchid-secret-metadata-') as folder:
        folder = Path(folder)
        config = folder / 'default.toml'
        config.write_text('[extend]\nuseDefault = true\n', encoding='utf-8')
        ignore = folder / 'empty.ignore'
        ignore.write_text('', encoding='utf-8')
        template = folder / 'metadata.tmpl'
        template.write_text(TEMPLATE, encoding='utf-8')
        report = folder / 'metadata.tsv'
        result = subprocess.run([executable, 'git', '--config', str(config), '--gitleaks-ignore-path', str(ignore),
                                 '--ignore-gitleaks-allow', '--redact=100', '--exit-code=3', '--no-banner', '--no-color',
                                 '--report-format=template', '--report-template', str(template), '--report-path', str(report),
                                 '--log-opts=--full-history --diff-merges=first-parent --no-ext-diff --no-textconv ' + revision,
                                 str(root)], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=600)
        diagnostics = result.stdout + '\n' + result.stderr
        # Do not return or persist scanner logs or raw match fields.
        count = re.search(r'\b(\d+) commits scanned\b', diagnostics)
        if (result.returncode not in (0, 3) or not count or int(count[1]) < minimum or
                re.search(r'\b(?:ERR|FTL)\b', diagnostics) or not report.is_file()):
            raise ValueError('Scanner or Git history coverage blocked')
        rows = parse_metadata(report.read_text(encoding='utf-8'))
        if bool(rows) != (result.returncode == 3):
            raise ValueError('Scanner exit status disagrees with metadata report')
        return revision, total, minimum, int(count[1]), rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, default=Path.cwd())
    parser.add_argument('--revision', default='HEAD')
    parser.add_argument('--gitleaks', required=True)
    parser.add_argument('--approved-baseline', type=Path)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    try:
        revision, reachable, minimum, scanned, rows = scan(args.repo.resolve(), args.gitleaks, args.revision)
        exceptions = []
        if args.approved_baseline:
            baseline = json.loads(args.approved_baseline.read_text(encoding='utf-8-sig'))
            if baseline.get('format') != 1 or not baseline.get('owner_approval'):
                raise ValueError('Unapproved baseline')
            exceptions = baseline['exceptions']
        unmatched = compare(rows, exceptions)
        report = {'check': 'CHK-10', 'status': 'failed' if unmatched else 'passed',
                  'revision': revision, 'version': VERSION, 'reachable_commits': reachable,
                  'commits_with_text_additions': minimum, 'commits_scanned': scanned,
                  'findings': rows, 'unapproved': unmatched}
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as error:
        report = {'check': 'CHK-10', 'status': 'blocked', 'error_type': type(error).__name__}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print('CHK-10:', report['status'], '| findings:', len(report.get('findings', [])),
          '| unapproved:', len(report.get('unapproved', [])))
    return {'passed': 0, 'failed': 1, 'blocked': 2}[report['status']]


if __name__ == '__main__':
    sys.exit(main())
