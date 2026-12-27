"""Synthetic tests for the first structural governance-check increment."""
import importlib.util
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location('governance', ROOT / 'scripts/check-governance.py')
G = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(G)
AUDIT_SPEC = importlib.util.spec_from_file_location('governance_audit', ROOT / 'scripts/audit-governance-dependencies.py')
A = importlib.util.module_from_spec(AUDIT_SPEC)
AUDIT_SPEC.loader.exec_module(A)
SECRET_SPEC = importlib.util.spec_from_file_location('governance_secrets', ROOT / 'scripts/audit-governance-secrets.py')
S = importlib.util.module_from_spec(SECRET_SPEC)
SECRET_SPEC.loader.exec_module(S)
QUALITY_SPEC = importlib.util.spec_from_file_location('governance_quality', ROOT / 'scripts/audit-governance-quality.py')
Q = importlib.util.module_from_spec(QUALITY_SPEC)
QUALITY_SPEC.loader.exec_module(Q)
CONTEXT_SPEC = importlib.util.spec_from_file_location('governance_context', ROOT / 'scripts/prepare-governance-context.py')
C = importlib.util.module_from_spec(CONTEXT_SPEC)
CONTEXT_SPEC.loader.exec_module(C)


class FakeTree:
    def __init__(self, documents):
        self.documents = documents
        self.entries = dict.fromkeys(documents)

    def text(self, path):
        return self.documents[path]


class StructuralChecks(unittest.TestCase):
    def test_private_paths_and_generated_files(self):
        for path in ('app/data/x', 'app/backups/x', 'app/runtime/x', '.env', 'src/.ENV.dev',
                     'appsettings.Production.json', 'a/appsettings.Dev.Local.json', 'a/bin/x',
                     'artifacts/test/results.json', 'p/token.pfx', 'src/OrchidApp.Web/wwwroot/uploads/plants/a.jpg'):
            with self.subTest(path=path):
                self.assertIsNotNone(G.prohibited(path))
        for path in ('.env.example', 'src/Program.cs', 'src/OrchidApp.Web/wwwroot/lib/bootstrap/dist/js/a.js'):
            with self.subTest(path=path):
                self.assertIsNone(G.prohibited(path))

    def test_current_and_historical_scope(self):
        self.assertTrue(G.governed_markdown('docs/history/index.md'))
        self.assertTrue(G.governed_markdown('tests/A/README.md'))
        self.assertFalse(G.governed_markdown('docs/history/releases/old.md'))
        self.assertFalse(G.governed_markdown('app/runtime/third-party.md'))

    def test_links_and_duplicate_anchors(self):
        self.assertEqual(G.anchors('# Hello, World!\n## Hello, World!\n## .NET 8\n'),
                         {'hello-world', 'hello-world-1', 'net-8'})
        tree = FakeTree({'docs/index.md': '[doc](guide.md#hello-world-1)\n'
                        '[case](Guide.md)\n[missing](guide.md#does-not-exist)\n'
                        '[encoded](space%20name.md)\n[ref][id]\n[id]: guide.md#net-8\n'
                        '[external](https://example.invalid/unknown)\n'
                        '```md\n[example](not-real.md)\n```\n'
                        'Inline `[example](not-real.md)`\n',
                         'docs/guide.md': '# Hello, World!\n## Hello, World!\n## .NET 8\n',
                         'docs/space name.md': '# OK\n'})
        result = [(reason, target) for _, reason, _, target in G.docs_findings(tree)]
        self.assertEqual(result, [('missing-target', 'Guide.md'), ('missing-anchor', 'guide.md#does-not-exist')])

    def test_markdown_link_destination_compatibility(self):
        text = ('[label](guide.md)\n![image](image.png)\n'
                '[a [b]](guide.md#anchor "title")\n'
                '[paren](path(a).md)\n[spaces](<space name.md>)\n')
        self.assertEqual(list(G.markdown_links(text)),
                         [('guide.md', 1), ('image.png', 2), ('guide.md#anchor', 3),
                          ('path(a).md', 4), ('<space name.md>', 5)])

    def test_markdown_link_malformed_destination_bounded(self):
        # Isolate the test so a backtracking regression fails rather than hangs CI.
        script = (
            "import runpy, sys; "
            "links = runpy.run_path(sys.argv[1])['markdown_links']; "
            "assert list(links('[](' + '!' * 10000)) == []; "
            "assert list(links('[valid](' + 'a' * 10000 + '.md)')) "
            "== [('a' * 10000 + '.md', 1)]"
        )
        subprocess.run([sys.executable, '-B', '-c', script,
                        str(ROOT / 'scripts/check-governance.py')],
                       check=True, capture_output=True, timeout=10)

    def test_escaping_and_reference(self):
        tree = FakeTree({'docs/index.md': '[outside](../../outside.md)\n[missing][x]\n'})
        self.assertEqual([row[1] for row in G.docs_findings(tree)],
                         ['outside-repository', 'undefined-reference'])

    def test_git_snapshot_excludes_untracked_and_dirty_working_tree(self):
        with tempfile.TemporaryDirectory(prefix='orchid-governance-test-') as folder:
            root = Path(folder)
            def git(*args):
                return subprocess.run(['git', *args], cwd=root, check=True, capture_output=True)
            git('init', '-q')
            (root / 'README.md').write_text('# Committed\n', encoding='utf-8')
            git('add', 'README.md')
            git('-c', 'user.name=Fixture', '-c', 'user.email=fixture@example.invalid',
                '-c', 'core.hooksPath=/dev/null', 'commit', '-qm', 'synthetic fixture')
            (root / 'README.md').write_text('# Dirty\n', encoding='utf-8')
            (root / '.env').write_text('SYNTHETIC_ONLY=not-a-real-password\n', encoding='utf-8')
            with G.Tree(root, 'HEAD') as tree:
                self.assertNotIn('.env', tree.entries)
                self.assertEqual(tree.text('README.md'), '# Committed\n')

    def test_migration_history_and_duplicate_timestamp(self):
        old = FakeTree({'database/migrations/202601011200_Old.sql': ''})
        old.entries['database/migrations/202601011200_Old.sql'] = ('100644', 'blob', 'aaa')
        new = FakeTree({})
        new.entries = old.entries.copy()
        new.entries['database/migrations/202601011200_Old.sql'] = ('100644', 'blob', 'bbb')
        new.entries['database/migrations/202601011200_Duplicate.sql'] = ('100644', 'blob', 'ccc')
        new.entries['database/migrations/202601021200_Valid.sql'] = ('100644', 'blob', 'ddd')
        self.assertEqual(len(list(G.migration_findings(old, new))), 2)
        new.entries['database/migrations/202601011200_Old.sql'] = old.entries['database/migrations/202601011200_Old.sql']
        del new.entries['database/migrations/202601011200_Duplicate.sql']
        self.assertEqual(list(G.migration_findings(old, new)), [])

    def test_baseline_does_not_hide_worsened_findings(self):
        link = {'path': 'docs/a.md', 'reason': 'missing-target', 'target': 'missing.md', 'line': 1}
        file = {'path': 'app/data/x', 'reason': 'data', 'mode': '100644', 'object': 'old'}
        findings = {'CHK-03': [dict(link, line=8), dict(link, line=9)],
                    'CHK-11': [dict(file, object='new')]}
        remaining = G.compare_baseline(findings, {'CHK-03': [link], 'CHK-11': [file]})
        self.assertEqual(len(remaining['CHK-03']), 1)
        self.assertEqual(len(remaining['CHK-11']), 2)
        with self.assertRaises(ValueError):
            G.compare_baseline({'CHK-08': []}, {'CHK-08': []})

    def test_routing_uses_documentation_map_and_changed_documents(self):
        tree = FakeTree({'docs/documentation-map.md':
                         '| Database scripts, schema, migrations, EF Core and SQL operations | [Creation](database-creation.md) |\n',
                         'docs/database-creation.md': '# creation\n'})
        self.assertEqual(G.required_dispositions(tree, {'database/migrations/new.sql', 'docs/changed.md'}),
                         {'docs/database-creation.md', 'docs/changed.md'})

    def test_feature_runner_routes_actual_testing_authorities(self):
        changed = {'scripts/run-feature-checks.py'}
        map_path = 'docs/documentation-map.md'
        tree = FakeTree({map_path: (ROOT / map_path).read_text(encoding='utf-8-sig')})
        self.assertEqual(G.route_subjects(changed), {'Tests, fixtures, CI and acceptance tooling'})
        required = G.required_dispositions(tree, changed)
        self.assertTrue({'docs/testing-evidence.md', 'CONTRIBUTING.md'}.issubset(required))

    def test_feature_runner_cannot_omit_documentation_dispositions(self):
        changed = {'scripts/run-feature-checks.py'}
        map_path = 'docs/documentation-map.md'
        tree = FakeTree({map_path: (ROOT / map_path).read_text(encoding='utf-8-sig')})
        required = G.required_dispositions(tree, changed)
        for path in required:
            tree.entries[path] = None
        body = '\n'.join('- ' + field + ': ' +
                         ('standard' if field == G.PR_FIELDS[1] else 'Synthetic fixture evidence')
                         for field in G.PR_FIELDS)
        missing = list(G.contribution_findings(body, required, changed, tree))
        self.assertTrue(required)
        self.assertEqual({row['path'] for check, row in missing if check == 'CHK-05' and
                          row['reason'] == 'required documentation disposition missing'}, required)
        body += '\n' + '\n'.join('- ' + path + ' | Reviewed - unaffected | Synthetic fixture rationale'
                                     for path in sorted(required))
        self.assertEqual(list(G.contribution_findings(body, required, changed, tree)), [])

    def test_pr_requires_fields_and_matching_dispositions(self):
        tree = FakeTree({'docs/a.md': '# A', 'docs/b.md': '# B'})
        body = '\n'.join('- ' + field + ': ' + ('standard' if field == G.PR_FIELDS[1] else 'Specific evidence')
                         for field in G.PR_FIELDS)
        body += '\n- `docs/a.md` | Updated | Revised actual operating procedure\n'
        body += '- `docs/b.md` | Reviewed - unaffected | Existing procedure remains applicable\n'
        required = {'docs/a.md', 'docs/b.md'}
        self.assertEqual(list(G.contribution_findings(body, required, {'docs/a.md'}, tree)), [])
        self.assertTrue(list(G.contribution_findings(body, required, set(), tree)))
        self.assertTrue(list(G.contribution_findings('', required, set(), tree)))


class DependencyAuditChecks(unittest.TestCase):
    def test_nuget_clean_and_vulnerable(self):
        report = {'version': 1, 'parameters': '--vulnerable --include-transitive',
                  'sources': ['https://api.nuget.org/v3/index.json'],
                  'projects': [{'path': 'src/App.csproj', 'frameworks': [{'framework': 'net8.0'}]}]}
        self.assertEqual(A.nuget_findings(report, 'src/App.csproj'), [])
        report['projects'][0]['frameworks'][0]['transitivePackages'] = [
            {'id': 'Example.Package', 'resolvedVersion': '1.0.0',
             'vulnerabilities': [{'severity': 'High', 'advisoryurl': 'https://example.invalid/advisory'}]}]
        self.assertEqual(A.nuget_findings(report, 'src/App.csproj')[0]['package'], 'Example.Package')
        report['problems'] = [{'level': 'error'}]
        with self.assertRaises(ValueError):
            A.nuget_findings(report, 'src/App.csproj')

    def test_nuget_sdk8_clean_project_omits_frameworks(self):
        report = {'version': 1, 'parameters': '--vulnerable --include-transitive',
                  'sources': ['https://api.nuget.org/v3/index.json'],
                  'projects': [{'path': 'src/App.csproj'}]}
        self.assertEqual(A.nuget_findings(report, 'src/App.csproj'), [])
        with self.assertRaises(ValueError):
            A.nuget_findings(dict(report, sources=[]), 'src/App.csproj')
        with self.assertRaises(ValueError):
            A.nuget_findings(dict(report, parameters='--outdated'), 'src/App.csproj')
        with self.assertRaises(ValueError):
            A.nuget_findings(dict(report, projects=[{'path': 'src/App.csproj', 'frameworks': None}]), 'src/App.csproj')

    def test_python_clean_vulnerable_and_skipped(self):
        report = {'dependencies': [{'name': 'example', 'version': '1.0.0', 'vulns': []}]}
        self.assertEqual(A.python_findings(report, 'requirements.txt'), [])
        report['dependencies'][0]['vulns'] = [{'id': 'SYNTHETIC-1', 'fix_versions': ['1.0.1']}]
        self.assertEqual(A.python_findings(report, 'requirements.txt')[0]['advisory'], 'SYNTHETIC-1')
        report['dependencies'][0]['skip_reason'] = 'incomplete'
        with self.assertRaises(ValueError):
            A.python_findings(report, 'requirements.txt')


class SecretAuditChecks(unittest.TestCase):
    def test_metadata_and_specific_baseline(self):
        sha = 'a' * 40
        rows = S.parse_metadata('generic-api-key\tfixture.txt\t5\t' + sha + '\tfixture-fingerprint\n')
        self.assertEqual(S.compare(rows, rows), [])
        self.assertEqual(S.compare(rows * 2, rows), rows)
        self.assertEqual(S.compare([dict(rows[0], commit='b' * 40)], rows), [dict(rows[0], commit='b' * 40)])
        self.assertNotIn('secret', rows[0])
        with self.assertRaises(ValueError):
            S.parse_metadata('invalid scanner output')


class QualityAuditChecks(unittest.TestCase):
    def test_compiler_warning_baseline_counts_exact_diagnostics(self):
        source = ROOT / 'scripts/example.cs'
        line = f'{source}(12,3): warning CS0001: Example diagnostic [Project.csproj]'
        rows = Q.compiler_findings(line + '\n' + line, ROOT, 'Project.csproj')
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]['path'], 'scripts/example.cs')
        self.assertEqual(rows[0]['line'], 12)
        self.assertEqual(Q.compare(rows, rows), [])
        self.assertEqual(Q.compare([dict(rows[0], line=13)], rows), [dict(rows[0], line=13)])

    def test_format_report_identity(self):
        rows = Q.format_findings([{'FilePath': str(ROOT / 'src/Example.cs'), 'FileChanges': [
            {'DiagnosticId': 'IDE0001', 'LineNumber': 7, 'FormatDescription': 'Synthetic diagnostic'}]}],
            ROOT, 'Project.csproj', 'style')
        self.assertEqual(rows[0]['path'], 'src/Example.cs')
        self.assertEqual(rows[0]['id'], 'IDE0001')


class ContextChecks(unittest.TestCase):
    def test_pr_cannot_expand_own_exceptions(self):
        first = {'format': 1, 'owner_approval': 'approved fixture', 'exceptions': {'CHK-11': [{'path': 'x', 'object': 'a'}]}}
        removed = dict(first, exceptions={'CHK-11': []})
        C.assert_nonexpanding(first, removed)
        changed = dict(first, exceptions={'CHK-11': [{'path': 'x', 'object': 'b'}]})
        with self.assertRaises(ValueError):
            C.assert_nonexpanding(first, changed)


if __name__ == '__main__':
    unittest.main()
