# Governance checks

Follow [contribution rules](../../CONTRIBUTING.md), the [documentation map](../../docs/documentation-map.md) and the [governance programme](../../docs/maintenance/development-governance-programme.md). The [governance workflow](../../.github/workflows/governance.yml) adds three jobs to the existing eight OrchidApp CI jobs; it does not replace application, schema, native, recovery, package or release testing. Verify actual hosted activation and acceptance in the programme record.

## Coverage and execution

| Area | Implementation and limits |
| --- | --- |
| CHK-01 | Committed SDK, target frameworks and declared workflow .NET 8 policy; existing build guard remains required. |
| CHK-02 | Web package declarations/lockfile, shared connector, EF/Pomelo major, current MariaDB runtime and explicit known development entry points; existing runtime and package tests remain required. Historical version-specific fixtures are not current-runtime requirements. |
| CHK-03 | Current root, docs, test and GitHub Markdown links/anchors, with historical index navigation retained. Git tree names are case-sensitive. Fenced/inline examples and fixed historical snapshots are excluded. External links, Word contents and general semantic accuracy need review. The standard-library parser supports common inline and reference links and headings, not a full GitHub Markdown renderer. |
| CHK-04 | Required governance/technical owners exist and are referenced in the map; human review of authority is required. |
| CHK-05 | Routed candidate document paths and direct Markdown/Word changes require explicit PR dispositions; a claimed update must match the Git diff. Standalone changes to the shared feature-check runner at scripts/run-feature-checks.py route to testing and acceptance-tooling owners in the map. Owner evaluates accuracy and deferrals. |
| CHK-06 | Central product version alignment, named release header and installer version derivation; actual artifact identity remains separate. |
| CHK-07 | Git diff whitespace, Release restore/build warnings across first-party projects, non-modifying analyzer/style verification at warning severity for Web/Launcher. Existing executable checks cover other test behaviour. No automatic formatting, no claim of every possible diagnostic. |
| CHK-08 | Parse tracked first-party Python, PowerShell and Bash (including the hook) without running scripts; PowerShell parser is the installed `pwsh`, not a substitute for existing Windows PowerShell behavioural tests. |
| CHK-09 | Audits direct/transitive resolved NuGet dependencies and Python requirements (including pinned audit-tool dependencies); advisory availability required, no automatic package changes. Does not audit every native binary or vulnerability type. |
| CHK-10 | Gitleaks 8.30.1 committed-history scan with full-history, merge diffs, metadata-only results, redacted diagnostics, explicit default detector rules and coverage guard; no untracked `.env`, no raw match reports or nested archive extraction. Hosted secret protection is separate. |
| CHK-11 | Prohibited tracked paths and object identities; existing exceptions frozen exactly, no confidentiality certification. |
| CHK-12 | Protect existing migration objects and new timestamp ordering, review presence of existing hook and schema CI steps. Actual migration, database creation, export/checksum drift and failed-DDL tests remain required in existing CI. |
| CHK-13 | PR mandatory fields, classification and disposition record; owner acceptance is a human gate before merge, post-merge evidence recorded afterwards. |

The structural checker reads committed Git objects, not untracked or dirty working-copy files. Commit through the normal hook before checking the intended revision; never bypass the schema-export hook. The PR workflow checks the merge candidate against the PR base, reruns on body edits and does not claim PR-only evidence on non-PR events. The dependency/quality jobs operate on the checked-out candidate, restore local build assets and do not start OrchidApp or run its operational scripts.

Run the synthetic checker tests from the repository root:

```powershell
python -B tests/Governance.Checks/checks.py -v
```

The synthetic suite includes long malformed and valid Markdown destination inputs in a subprocess with a ten-second timeout, to detect exponential regular-expression backtracking without hanging the CI job. It also checks supported link forms and existing link/anchor behaviour. It does not establish general Markdown parser completeness or performance for every possible input.

For local structural validation, supply the reviewed base revision. On Windows use the installed Git Bash path rather than the WSL launcher if needed. Outputs should be outside the repository (or an explicitly ignored evidence directory), not committed. Include `--pr-body` with a file containing the same body submitted to the PR for CHK-05/13.

```powershell
$base = 'reviewed-base-commit'
$out = Join-Path $env:TEMP 'orchid-governance-structure.json'
python -B scripts/check-governance.py --base $base --bash 'C:\Program Files\Git\bin\bash.exe' --approved-baseline tests/Governance.Checks/structural-baseline.json --output $out
```

Use .NET 8, Python 3.14, PowerShell 7 and Bash as in CI. To audit code quality, provide a new evidence directory (the checker refuses to overwrite previous evidence):

```powershell
python -B scripts/audit-governance-quality.py --evidence (Join-Path $env:TEMP ('orchid-quality-' + [guid]::NewGuid().ToString('N'))) --approved-baseline tests/Governance.Checks/quality-baseline.json
```

The dependency audit requires current restored project assets and a dedicated Python virtual environment with the exact approved [audit requirements](audit-requirements.txt). Do not install the audit tool into the application's environment. On Windows, point `--pip-python` at the virtual environment's Python executable:

```powershell
$venv = Join-Path $env:TEMP ('orchid-audit-' + [guid]::NewGuid().ToString('N'))
python -m venv $venv
if ($LASTEXITCODE -ne 0) { throw 'Audit environment creation failed' }
$auditPython = Join-Path $venv 'Scripts/python.exe'
& $auditPython -m pip install -r tests/Governance.Checks/audit-requirements.txt
if ($LASTEXITCODE -ne 0) { throw 'Audit tool install failed' }
python -B scripts/audit-governance-dependencies.py --pip-python $auditPython --output (Join-Path $env:TEMP 'orchid-dependencies.json')
```

Obtain the pinned Gitleaks executable from the [upstream release](https://github.com/gitleaks/gitleaks/releases/tag/v8.30.1), verify its archive against the published SHA-256 manifest and release asset digest before extraction, and keep it outside the repository. The CI Linux archive digest is pinned in the workflow. For a local installed path:

```powershell
python -B scripts/audit-governance-secrets.py --gitleaks 'C:\path\to\gitleaks.exe' --approved-baseline tests/Governance.Checks/secret-baseline.json --output (Join-Path $env:TEMP 'orchid-secret-metadata.json')
```

Do not paste identified credential values or publish raw scanner/build logs. Review actual structured results, including not-executed/partial statuses, and retain local raw diagnostic logs privately where needed. A missing scanner, malformed result or blocked advisory query is not a pass. The three CI jobs do not verify hosted settings: those are verified separately in the programme.

## Approved exception handling

The [structural baseline](structural-baseline.json), [secret baseline](secret-baseline.json) and [quality baseline](quality-baseline.json) record exact observed exceptions or zero findings. See approved DG-05-B01 through B05 in the governance programme. They are not blanket exclusions. A changed prohibited object's identity, changed runtime guard, new link finding, new diagnostic or unmatched secret metadata fails validation. Remove stale structural exceptions when resolving their findings in the same controlled change. The [`prepare-governance-context.py` guard](../../scripts/prepare-governance-context.py) prevents a PR from expanding its own exceptions compared with the accepted base, apart from the explicit initial Activity 05 bootstrap. Any future expansion requires a separately approved governance-control change; do not weaken the check merely to pass a contribution. No secret value is stored in the exception files.

No rule, tool or baseline is changed without the contribution process and owner approval. Preserve established platform CI, local hook and acceptance requirements; CI cannot decide semantic correctness, valid architectural reuse or whether an owner genuinely approved a decision.
