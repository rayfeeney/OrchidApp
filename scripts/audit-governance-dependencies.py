"""Audit resolved project and Python dependency inventories without fixing them.

Requires restored project assets and an isolated, provisioned pip-audit tool.
External advisory data is required. Fail closed on missing/malformed scans.
Only structured package identity and advisory information is emitted.
"""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import xml.etree.ElementTree as ET


def nuget_findings(report, expected):
    if (report.get('version') != 1 or report.get('problems') or
            set(report.get('parameters', '').split()) != {'--vulnerable', '--include-transitive'} or
            not isinstance(report.get('sources'), list) or not report['sources'] or
            any(not isinstance(source, str) or not source.strip() for source in report['sources'])):
        raise ValueError('NuGet audit returned unsupported format or reported problems')
    projects = report.get('projects')
    if not isinstance(projects, list) or len(projects) != 1:
        raise ValueError('NuGet audit did not return the expected project')
    project = projects[0]
    if Path(project['path']).name != Path(expected).name:
        raise ValueError('NuGet audit returned an unexpected project')
    # .NET SDK 8.0.428 omits frameworks entirely in a successful, filtered
    # report when no vulnerabilities are found (observed on the DEV PC).
    # The caller also requires exit 0 and no stderr. Do not accept a null,
    # malformed or unexpectedly empty supplied framework inventory.
    if 'frameworks' not in project:
        return []
    if not isinstance(project['frameworks'], list) or not project['frameworks']:
        raise ValueError('Malformed NuGet framework inventory')
    findings = []
    for framework in project['frameworks']:
        if not isinstance(framework, dict) or not framework.get('framework'):
            raise ValueError('Malformed NuGet framework entry')
        for group in ('topLevelPackages', 'transitivePackages'):
            for package in framework.get(group, []):
                vulnerabilities = package.get('vulnerabilities')
                if not isinstance(vulnerabilities, list) or not vulnerabilities:
                    raise ValueError('Vulnerability-filtered package has no advisory information')
                for advisory in vulnerabilities:
                    findings.append({'ecosystem': 'NuGet', 'project': expected, 'framework': framework['framework'],
                                     'package': package['id'], 'version': package['resolvedVersion'],
                                     'severity': advisory['severity'], 'advisory': advisory['advisoryurl']})
    return findings


def python_findings(report, requirement_path):
    if not isinstance(report.get('dependencies'), list) or not report['dependencies']:
        raise ValueError('Python audit did not return a resolved dependency inventory')
    findings = []
    for package in report['dependencies']:
        if package.get('skip_reason') or not isinstance(package.get('vulns'), list):
            raise ValueError('Python audit skipped a dependency or returned malformed data')
        for advisory in package['vulns']:
            findings.append({'ecosystem': 'PyPI', 'project': requirement_path, 'package': package['name'],
                             'version': package['version'], 'advisory': advisory['id'],
                             'fixed_versions': advisory.get('fix_versions', [])})
    return findings


def tracked_paths(root):
    result = subprocess.check_output(['git', 'ls-files', '-z'], cwd=root)
    return [p.decode('utf-8') for p in result.split(b'\0') if p]


class AuditBlocked(ValueError):
    def __init__(self, project, completed, findings):
        super().__init__('Dependency audit incomplete for ' + project)
        self.project = project
        self.completed = list(completed)
        self.findings = list(findings)


def audit(root, pip_python):
    paths = tracked_paths(root)
    projects = [p for p in paths if p.endswith('.csproj') and p.startswith(('src/', 'tests/'))
                and list(ET.parse(root / p).iter('PackageReference'))]
    requirements = [p for p in paths if p.startswith(('tests/', 'scripts/')) and
                    Path(p).name in ('requirements.txt', 'audit-requirements.txt')]
    if not projects or not requirements:
        raise ValueError('Expected dependency manifests not identified')
    findings = []
    completed = []
    for project in projects:
        result = subprocess.run(['dotnet', 'list', project, 'package', '--vulnerable', '--include-transitive',
                                 '--format', 'json', '--output-version', '1'], cwd=root,
                                capture_output=True, text=True, timeout=300)
        try:
            if result.returncode or result.stderr.strip():
                raise ValueError('NuGet audit blocked')
            findings.extend(nuget_findings(json.loads(result.stdout), project))
        except (ValueError, KeyError, TypeError, AttributeError):
            raise AuditBlocked(project, completed, findings) from None
        completed.append(project)
    for requirement in requirements:
        result = subprocess.run([pip_python, '-m', 'pip_audit', '--requirement', requirement, '--format', 'json',
                                 '--progress-spinner', 'off'], cwd=root, capture_output=True, text=True, timeout=300)
        try:
            if result.returncode not in (0, 1):
                raise ValueError('Python audit blocked')
            rows = python_findings(json.loads(result.stdout), requirement)
            if bool(rows) != (result.returncode == 1):
                raise ValueError('Python audit exit status and advisory report disagree')
            findings.extend(rows)
        except (ValueError, KeyError, TypeError, AttributeError):
            raise AuditBlocked(requirement, completed, findings) from None
        completed.append(requirement)
    return completed, findings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, default=Path.cwd())
    parser.add_argument('--pip-python', required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    try:
        completed, findings = audit(args.repo.resolve(), args.pip_python)
        status = 'failed' if findings else 'passed'
        report = {'check': 'CHK-09', 'status': status, 'scanned': completed, 'findings': findings}
    except AuditBlocked as error:
        report = {'check': 'CHK-09', 'status': 'blocked', 'blocked_manifest': error.project,
                  'scanned': error.completed, 'findings': error.findings}
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as error:
        # Do not echo subprocess output, source URLs, or private configuration.
        report = {'check': 'CHK-09', 'status': 'blocked', 'error_type': type(error).__name__}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print('CHK-09:', report['status'], '| audited:', len(report.get('scanned', [])),
          '| findings:', len(report.get('findings', [])))
    if report.get('blocked_manifest'):
        print('Blocked manifest:', report['blocked_manifest'])
    return {'passed': 0, 'failed': 1, 'blocked': 2}[report['status']]


if __name__ == '__main__':
    sys.exit(main())
