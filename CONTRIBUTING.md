# Contributing to OrchidApp

Start with [developer setup](docs/development-setup.md) and the [documentation ownership map](docs/documentation-map.md). Run repository commands from the root. Use isolated development data, never the live collection.

## Development process and acceptance

Follow [AGENTS.md](AGENTS.md) in every development activity. The approved governance decisions and delivery status are recorded in the [governance programme](docs/maintenance/development-governance-programme.md). Use existing GitHub issues and pull requests for individual changes, and a repository-controlled work package or programme for significant work. Link evidence rather than duplicating it.

### Classification

Agree classification before implementation. Escalate if risk or scope increases.

| Classification | Examples | Additional evidence |
| --- | --- | --- |
| Minor | Typographic/link fixes and narrow factual documentation corrections | Brief impact assessment, proportionate validation |
| Standard | Defect fixes, features, workflow changes | Detailed impact assessment, material decision records and applicable regression evidence |
| Significant | Architectural/runtime changes, new dependencies, database engine migration, major packaging changes | Controlled work package/programme, explicit material decisions, verified baseline and repeat regression, independent review |

All classifications require approved scope, explicit acceptance criteria, applicable architecture review, documentation impact, validation, owner acceptance, scoped Git workflow and recorded completion. Do not classify risky changes as minor to bypass safeguards.

### Lifecycle and gates

| Stage | Mandatory work and evidence |
| --- | --- |
| 1. Requirements | Establish approved scope, exclusions, classification, acceptance criteria, source revision and working-tree status. |
| 2. Pre-implementation | Record comparable implementations/contracts, reuse or intentional differences, affected platforms, dependencies, database/configuration/recovery implications, documentation impact and applicable tests. Explain non-applicable areas. |
| 3. Design approval | Assign unique references to material decisions, record rationale and owner approval/rejection/deferral. Stop on unresolved material decisions or scope changes. |
| 4. Implementation | Use a dedicated scoped branch from the appropriate verified main. Implement only approved changes, tests and documentation; preserve unrelated work. |
| 5. Validation | Record commands, revision, results and limits; review diff and applicable automated controls. Significant changes require independent review of implementation and evidence before acceptance. |
| 6. Review and acceptance | Trace each criterion to implementation and evidence; reconcile document dispositions and exceptions. Obtain owner acceptance before merge. CI success alone is insufficient. |
| 7. Merge and verification | Use a pull request, verify applicable CI on the accepted revision and post-merge CI. No routine bypass. |
| 8. Completion | Record actual closure, reconcile current project/issue/programme status, and complete repository housekeeping under AGENTS.md. |

The owner controls material decisions, acceptance, expenditure, releases and operational deployments. Record approval in the issue, PR or repository-controlled work record, not solely in conversation history. If changes invalidate evidence on the accepted revision, repeat affected checks and renew acceptance where material. Record exceptions with scope, reason, risk, explicit owner approval and tracked follow-up; exceptions are not passed tests. Record unrelated findings as separate work.

### Definition of completion and ongoing governance

Verify the approved scope and each acceptance criterion; record decisions, compliance with technical standards, documentation dispositions and actual validation. Resolve required limitations or obtain a specific approved deferral. Closure requires owner acceptance, merged PR, applicable post-merge CI results, reconciled status and verified housekeeping. Do not silently close failed or blocked criteria.

Changes to standards, tooling, check thresholds and baselines require the same controlled scope, evidence and approval as other development. Review the relevant control when governance failures recur, and review applicability of standards for significant changes. Do not reopen completed work without new evidence.

### Required contribution evidence

Use the [pull request template](.github/pull_request_template.md) as the consolidated record or link the approved work record containing the same information. Identify scope, classification, baseline revision, acceptance criteria, design decisions, implementation/platform impacts, documentation dispositions, validation and outstanding limitations. Record owner acceptance before merge and completion evidence after merge.

For pull requests, retain the exact template field labels, fill their values (or link a specific approved work record), and list each routed documentation path as a bullet with the literal format `path | disposition | specific reason or evidence`. The governance checker reads the routing table in the documentation map, verifies the candidate paths and checks claimed updates against the reviewed Git diff. It does not prove the truth of rationale or owner approval; record the owner acceptance in the PR before merge. Do not claim post-merge checks before they occur. See the [governance check suite](tests/Governance.Checks/README.md) for commands, scope and baseline handling.

## Technical standards

The [documentation ownership map](docs/documentation-map.md) identifies the technical contracts. Preserve established implementation patterns and naming conventions; do not introduce new patterns or dependencies without demonstrated need and owner approval. Avoid duplication, speculative abstractions and unnecessary platform divergence. Apply these minimum practices to changed code without unrelated historical remediation.

| Technology | Required practices |
| --- | --- |
| C# / .NET | Supported .NET 8 SDK/runtime and existing conventions; meaningful PascalCase types/public members and camelCase locals/parameters; nullable references, async I/O, deterministic disposal and explicit failure handling. Reuse shared services; do not hide exceptions or present failures as success. Review resolved dependencies and lockfiles. |
| Razor / HTML / CSS / JavaScript | Reuse components and navigation/validation conventions; use meaningful labels, keyboard/focus support, readable contrast, responsive layout, safe output encoding and server-side validation. Verify affected browser/mobile flows. |
| SQL / MariaDB | Canonical schema, naming, collation, transaction and migration contracts; parameterised values/trusted identifiers, explicit targets, stored procedures for structural writes and EF Core for other writes. Never edit applied history/generated exports manually. Validate fresh creation, migration, rollback boundaries and applicable Linux behaviour. |
| PowerShell | Supported PowerShell versions, safe path/argument quoting, explicit target validation, checked errors and native exit codes, safe diagnostics; guard destructive operations and preserve recovery markers. |
| Python | Clear names, explicit arguments, context managers for resources, checked subprocess results, meaningful errors and isolated fixtures. Separate policy from live operations; no destructive tests against collection endpoints. |
| Bash | Quote expansions and paths, check exit statuses and target/ownership boundaries, appropriate error/cleanup handling; avoid unsafe expansion, ambiguous deletion, exposed credentials and unvalidated recovery operations. |

Apply formatting, static analysis, syntax checks and build-warning policy proportionately. Establish evidenced baselines and prevent new/worsened violations; do not mass-format or silence warnings merely to pass. Tool choices, thresholds and exceptions are governed changes. Preserve existing executable checks and activate additional approved checks only after validation.

## Documentation impact and maintenance

Before implementation use [documentation impact routing](docs/documentation-map.md#documentation-impact-routing) to identify potentially affected authorities and platform/user guides. Record each document and one disposition:

| Disposition | Required evidence |
| --- | --- |
| Updated | Exact path and checks of amended content. |
| Reviewed – unaffected | Specific reason the current content remains correct. |
| Approved deferral | Owner approval, reason, limitation/risk and tracked follow-up. Do not present deferred work as complete. |
| Superseded | Preserved historical context, replacement pointer and corrected incoming links/index/map. |

Validate applicable links, anchors, paths, commands, versions, setting names/defaults, platform scope and workflows against the implementation. Check affected user guides and shared Windows/Linux content; preserve useful screenshots and render/inspect all amended Word pages. Identify outstanding device validation. Do not satisfy impact assessment merely by touching a document. Maintain current status and release/upgrade requirements; preserve original historical evidence.

## Validation selection and evidence

| Change area | Applicable checks |
| --- | --- |
| Documentation | Internal links/anchors; compare commands, settings, versions and workflows to source; render/inspect changed Word guides. No application build required solely for docs unless affected or otherwise required by CI. |
| Application / UI | Affected feature/regression, SQL/HTTP/browser checks; responsive/accessibility workflows. Add or amend meaningful regression tests for changed behaviour. |
| Database / configuration | Fresh schema, migration, checksums, integrity/transaction and configuration defaults; isolated integration and cross-platform behaviour where affected. |
| Dependencies / runtimes | Resolved dependency/security review, locked restore, applicable builds, regression and platform compatibility. |
| Packaging / recovery | Validate actual artifacts, applicable install, upgrade, backup, restoration, rollback, data/photo/settings persistence and restart. |
| Significant | Verified before/after regression baseline; independent technical review; record limitations. |

Use the maintained [test inventory](docs/testing-evidence.md), existing fixtures and subject contracts to select checks. Distinguish Passed, Failed, Blocked, Not executed and Not applicable, with reasons for exclusions. Retain actual commands, revision, environment and results. Local checks, CI, installed fixtures and operational acceptance are distinct. Never run destructive tests on operational data or weaken meaningful assertions.

## Security and repository hygiene

Never commit credentials, private keys, private configuration, live collection data or backups. Use synthetic or explicitly approved sanitised specimens; preserve originals/checksums. Review diagnostic logs for private values; preserve parameterisation, explicit targeting, access boundaries, backup and destructive-operation safeguards. Review dependency vulnerabilities, compatibility and licensing. Exclude unnecessary generated artifacts, local runtime data and temporary files.

Recurring dependency and secret scanning, prohibited-path checks and approved baselines are part of the agreed programme; verify activation/results before claiming compliance. Record findings and assessed risks; no new/worsened violation may be waived without specific justified owner approval and tracked follow-up. Classification of existing tracked artifacts is not authority for deletion or history rewrite.

## Release and deployment acceptance

Release creation, publication and operational deployment require explicit owner approval. Retain the approved revision, versions, artifact names/sizes/SHA-256/signing evidence, applicable regression and compliance results, current technical/user documentation, release notes, supported installation/upgrade and recovery evidence and accepted limitations. Reconcile current state and the release/upgrade checklist. Test actual release artifacts; distinguish installed fixtures from CI and operational deployment. Explicitly record untested paths. Follow the existing platform contracts; release acceptance does not authorise live deployment.

## Required contracts

- MariaDB is the supported database engine. Validate case, collation and SQL behaviour on Linux as well as affected Windows packaging workflows.
- A fresh database is created from schema and required reference seeds alone; migrations apply only after creation. See [database creation](docs/database-creation.md) for baseline requirements and current blockers.
- Bespoke environment monitoring belongs only to the owner's local installation. General users/developers must not need those feeds, permissions or objects. Leave Monitoring:Enabled false; see the [activation boundary](docs/environment-summary-platform.md).
- Respect [architecture](docs/architecture.md), [temporal behaviour](docs/temporal-design.md) and [Windows upgrade safety](docs/windows-upgrade-contract.md). Requirements are not claims that every current failure path is already enforced.

## Changes to the database

For a compatible change after creation, add a new database/migrations/YYYYMMDDHHMM_Name.sql with a unique, ordered timestamp. Never edit applied history. Apply only to an existing, correctly baselined isolated database after a recoverable backup. Do not use migration replay to initialise a fresh environment.

```powershell
pwsh ./database/scripts/Apply-Migrations.ps1
```

Supply all five explicit MARIADB_HOST, MARIADB_PORT, MARIADB_DATABASE, MARIADB_USER and MARIADB_PASSWORD values. All PowerShell entry points use one canonical runner; the compatibility alias delegates to it, and dev-runner applies then exports for review. Desktop uses the matching C# policy plus its existing backup gate. See [migration runners](docs/migration-runners.md) for PlanOnly, raw-byte checksums, chronology, missing-file/baseline exceptions, incomplete markers and recovery. DDL failures can leave partial state; do not remove a pending marker to force a retry.

Schema and checksums are generated through database/scripts/Export-MariaDBSchema.ps1. Do not manually edit database/schema/ or database/checksums/schema.json. The pre-commit hook runs the exporter on every commit and stages generated changes; an export failure aborts. Review both the staged diff and finished commit so unrelated database changes cannot slip in. Use required hooks, not --no-verify. CI cannot prove local hook use.

Export preflight refuses pending migrations or database history older than the source schema cutoff before writing schema/checksum files. Apply reviewed migrations to the isolated development/export target first; the exporter does not migrate automatically. `pwsh ./tests/LifecycleClosure.Checks/ExportPreflight.Checks.ps1` checks policy without a DB; the lifecycle database suite verifies blocked exports leave all source bytes unchanged and migrated exports succeed. Restore all matching generated artifacts if a previous commit exported old definitions; do not adjust only bootstrap timestamps.

Development credentials already live in the repository-root `.env`. With the development app stopped, use `pwsh ./scripts/DevSetup/update-database.ps1`: it reads the five MARIADB settings, backs up SQL outside the repo and applies pending migrations. The hook uses `scripts/DevSetup/export-schema.ps1` and reads the same file, including for GUI commits. Do not print/commit the private file, ask the owner to re-enter its credentials, or run this workflow on a collection database. Low-level operational scripts keep their explicit environment contract. Check parsing with `pwsh ./tests/DevelopmentSetup.Checks/DotEnv.Checks.ps1`; check real update/backup/Git behavior with `pwsh ./tests/DevelopmentSetup.Checks/DatabaseUpdate.Checks.ps1` on an explicitly selected disposable server.

## Application and UI changes

Keep structural lifecycle writes in the intended stored procedures and other writes in the established EF Core patterns. Use asynchronous database I/O, parameterised values, trusted procedure identifiers and shared IStoredProcedureExecutor where appropriate. Do not hide operational failures or turn them into successful writes. Review calendar dates versus timestamps, same-day ties and ended-plant behaviour when changing lifecycle flows.

Use shared Razor components and preserve validated local return destinations on GET, POST, errors, Cancel and successful saves; see [navigation](docs/navigation.md). Reuse the sanitiser/editor/storage contract for [rich notes](docs/rich-notes.md). Check actual mobile workflows where affected. Update user-facing labels and screenshot references together with code.

## Documentation and history

Follow [AGENTS.md](AGENTS.md). Every code, SQL, config, dependency, script or packaging change requires a documentation impact check and affected guide updates in the same change. State which docs changed, or specifically why none were affected. Keep new supporting reports under docs/. Record new unresolved gaps and remaining acceptance in [the current work list](docs/current-state.md). The [completed C01–C20 backlog](docs/history/code-change-backlog.md) preserves implementation and closure evidence.

Move superseded/inapplicable docs to docs/history/, preserve their context and update current incoming links. Do not delete recent change evidence simply because its intermediate behaviour is superseded. Maintain shared content in both platform Word guides together, preserve useful screenshots and render/inspect all pages after edits. Word originals are the maintained sources; historic release PDFs are not current editing masters. Preserve licence texts and required notices.

## Validate locally

Multi-database Block 1 backup policy checks run with `python tests/LinuxBackup.Checks/nightly_checks.py`.
Block 2 phase 1 checks run with `python tests/LinuxBackup.Checks/standby_checks.py`;
they include an actual local crypt backend when rclone is installed, but never a
live cloud or database. PREPARED_RESTORE_PENDING is staging, not restore acceptance.
Candidate data-stage policy runs with `python tests/LinuxBackup.Checks/standby_database_checks.py`.
The separate `standby_native_linux.py` needs a disposable non-root Linux runner,
Docker and MariaDB 11.8 tools; it creates its own network-none 10.11.14 source and
accepts no live endpoint. Data-stage success is still application acceptance pending.
Matching-publication checks run with `python tests/LinuxBackup.Checks/standby_publication_checks.py`;
all DLL/settings fixtures are synthetic and no application is executed.
Application rehearsal policy runs with `python tests/LinuxBackup.Checks/standby_application_checks.py`;
Linux also launches its own synthetic loopback HTTP fixture and checks process
ownership and response bounds. It never launches the real application or uses a
live database. The native cross-version fixture checks target-only grants/definers;
real ARM64 application and CRUD acceptance remain separate Pi 2 checks.
Application policy also tests explicit six-view definer mapping and preservation of
failed-attempt reports on token-authorized fresh-clone retry. The native fixture
includes missing remote definers, locked local view ownership and SELECT-only grants.
It also includes Govee/Tapo/location views reading Orchid tables, verifies all three
fail after the companion Orchid SELECT grant is revoked, then succeed when it is
restored. Both schemas must be selected before restore policy can grant reads.
Its Enphase fixture now includes a derived aggregation/join and named timezone
conversion, fault-injects the target's first missing column-metadata response,
then verifies with real SQL the exact recovered column
contract, and UTC/London winter/summer behavior after candidate restart. Policy
tests also exercise the narrow column fallback and candidate-only timezone setup.
The optional Windows-native `nightly_native_windows.py` creates its own network-disabled,
pipe-only MariaDB fixture requiring its existing fixed Windows MariaDB 10.11 installation path (not the current packaged 11.8.9 runtime) and retains its files under ignored feature-check artifacts;
it accepts no live endpoint. Read the [operating contract and evidence](docs/user-guides/linux/nightly-multi-database-backup.md).
Neither these checks nor successful backup certify Block 2 or full application recovery.

Operational historical adoption safety/interruption checks run with `python tests/HistoricalUpgrade.Checks/live_adoption_checks.py`. The separate guarded Linux/MariaDB core check uses `python tests/HistoricalUpgrade.Checks/preflight.py --specimen <verified-review-asset> --adopt-and-migrate --operational-adoption-checks` and is wired into the manual historical workflow. It owns a new disposable server, never an installed collection. Real systemd and recovery approval are separate; see [historical adoption scope](docs/maintenance/pi130-operational-adoption.md). The operational CLI is not a test runner and must not be exercised against Pi 1 during development.

Historical Linux pure checks run with `python tests/HistoricalUpgrade.Checks/checks.py`; package policy checks run with `pwsh ./tests/HistoricalUpgrade.Checks/Packaging.Checks.ps1`. Database commands retain original read-only and exact reviewed adoption modes. Explicit application mode additionally builds/runs real ARM64 packages, exercises plant actions and app-only updates, and invokes actual paired backup/restore after broken-app and failed-DDL injections. These fixture commands are confined to new owned network-none restores and accept no live endpoint. The separate operational adoption procedure above has its own approval and recovery gates. Use the [commands and prerequisites](tests/HistoricalUpgrade.Checks/README.md) and [actual evidence/limits](docs/maintenance/historical-linux-application-recovery.md). The fixture release is already published. Full hosted acceptance 40777537302 passed on the identical merged source tree; normal post-merge CI 40780100240 also passed. See [current status and remaining acceptance](docs/current-state.md). Future code changes still need their own relevant CI results.

Greenhouse execution is disjoint: the normal feature run covers isolated calculations/cache/policy; `--mode greenhouse-db` covers only guarded SQL loading/performance/net-cost suites. Successful logs must identify the selected suites with no mixed mode; the runner records/fails `modeEvidence` accordingly. Direct preview arguments require the connection to be cleared. See [CI mode evidence](docs/maintenance/ci-greenhouse-modes.md). Existing CI jobs and database safeguards remain separate and unchanged.

The existing lifecycle database runner also executes `tests/LifecycleClosure.Checks/ValidationMessages.Checks.py` against its generated upgraded and schema-only fixtures. It verifies rendered server-side errors, unchanged records on rejection and valid correction/save/reopen. See [plant-event message evidence](docs/maintenance/event-validation-messages.md); never run fixture tests against an installed collection.

Build the affected web application:

```powershell
dotnet build src/OrchidApp.Web/OrchidApp.Web.csproj --configuration Release
```

Choose relevant executable checks (these use dotnet run, not a conventional test discovery command):

```powershell
dotnet run --configuration Release --project tests/RichNotes.Checks/RichNotes.Checks.csproj
dotnet run --configuration Release --project tests/Navigation.Checks/Navigation.Checks.csproj
dotnet run --configuration Release --project tests/NameSearch.Checks/NameSearch.Checks.csproj
dotnet run --configuration Release --project tests/EnvironmentSummary.Checks/EnvironmentSummary.Checks.csproj
dotnet run --configuration Release --project tests/GreenhouseCharts.Checks/GreenhouseCharts.Checks.csproj
dotnet run --configuration Release --project tests/SchemaBaseline.Checks/SchemaBaseline.Checks.csproj
dotnet run --configuration Release --project tests/MigrationHistory.Checks/MigrationHistory.Checks.csproj
```

Schema creation/baseline integration checks also use pwsh ./tests/SchemaBaseline.Checks/Database.Checks.ps1 with explicit credentials for an isolated MariaDB server; they create/drop only a generated test database. See the [creation contract](docs/database-creation.md).

C16 provides pwsh ./tests/DevelopmentSetup.Checks/Configuration.Checks.ps1 and the native photo probe used by scripts/DevSetup/run.ps1; see [developer setup](docs/development-setup.md).

C04 also provides database-free PowerShell policy checks and isolated database/Desktop integration checks under tests/MigrationHistory.Checks; see the [runner guide](docs/migration-runners.md).

C06/C07 provide source-capture checks, payload compatibility checks on PowerShell 7/Windows PowerShell and an isolated Windows MariaDB backup/restore round trip under tests/BackupRestore.Checks. See [Windows archive checks](docs/windows-backup-format.md) for prerequisites, generated source/target fixtures and scope. Never run destructive restore experiments against a collection database.

C08 extends those checks with persistent recovery/cloud-copy policy, partial SQL failure, post-import photo verification failure and locked upload/settings replacement. Explicit retained-input and original-safety recovery must succeed on disposable fixtures before delivery. Keep the fixture parent short for native Windows MariaDB paths. See [C08 evidence](docs/maintenance/c08-restore-recovery.md).

C10 extends the same executable and database suites with atomic migration state, interrupted-copy reconciliation, ownership/source precedence and readiness-aware completion. Keep the original quiescent: even restarting its database changes raw fingerprint evidence. Missing/changed target files after readiness must not be repaired by blindly recopying a raw database. See [C10 evidence](docs/maintenance/c10-migration-reconciliation.md).

C09 adds tests/BackupRestore.Checks/Retention.Checks.ps1 on both PowerShell versions and real backup retention cases in the disposable database suite. Desktop.Checks.ps1 also checks the protected pre-migration invocation using its recording-only BackupFixture.ps1. Verify unrelated/pinned/pre-upgrade files survive before changing retention. See [C09 evidence](docs/maintenance/c09-backup-retention.md).

Default checks use isolated/substitute data and SQL translation where designed. Optional greenhouse DB/benchmark modes require a disposable instance, never the owner's production database; see the [local guide](docs/local-installation/greenhouse-monitoring.md). Passing these does not prove live save/reopen, native image processing, device behaviour, installer safety or restore completeness.

For docs-only work, check paths, links, commands, setting names, platform scope and Word rendering rather than requiring an app build. For database, backup/restore and package changes, validate the actual affected workflow on an isolated supported target. Preserve the recovery input and verify records, photos, settings and restart behaviour. Inspect git diff --check, staged changes and the completed commit.

## Current CI limits

C11/C12/C13/C14 provide `pwsh ./tests/LifecycleClosure.Checks/Database.Checks.ps1` with explicit MARIADB_HOST/PORT/USER/PASSWORD for a disposable server, Python 3 and .NET 8. It stages the real prior procedure with a synthetic prior-cutoff manifest, reproduces partial failure, applies the current migration package via the canonical runner, checks guarded export/checksums/history/data preservation, then runs closure, ended-plant/date, structural transaction/concurrency and history-order SQL/HTTP suites against upgraded and migration-free fresh-created databases. It drops only generated fixture DBs. `-ExportSchema` is a maintainer-only source-regeneration option, not needed by CI/operators. See [C11 evidence](docs/maintenance/c11-manual-closure.md) and [C12 evidence](docs/maintenance/c12-ended-plant-policy.md). Never inject failure triggers into a collection database. C14 adds `HistoryOrdering.Checks.py` to that same fixture runner and tests the actual Details HTML on equal timestamps/IDs, corrected dates, repeated reads and local clock-hour ties; see [C14 evidence](docs/maintenance/c14-history-ordering.md). C13 checks use persistent connections and observable server lock waits, caller-owned transactions and injected mid-operation errors; see [C13 evidence](docs/maintenance/c13-structural-transactions.md).

C17 provides `python3 tests/LinuxBackup.Checks/checks.py` for archive/service/retention policy and `pwsh ./tests/LinuxBackup.Checks/Database.Checks.ps1` for a generated canonical-schema database on an explicitly selected disposable MariaDB server. Supply explicit MARIADB_HOST, MARIADB_PORT, MARIADB_USER and MARIADB_PASSWORD. The latter drops only its generated database but acquires a server-wide read lock; never target a collection server. Native checks use service/cloud adapters, while an additional rclone crypt test uses local disposable encrypted storage when rclone is installed. The Linux paired backup and recovery CI job exercises these paths on disposable fixtures; actual installed service/scheduler/provider acceptance is separate and must be verified for each applicable deployment. See [C17 evidence](docs/maintenance/c17-linux-paired-backup.md).

C05 replaces CI's duplicated schema assembly loops with the production schema-only creator in a stage without migration SQL. A separate 44-check disposable suite verifies seeds, baseline identity, usable views/plant records, a once-only later migration and negative creation cases. The canonical database is exported and checked for drift separately. See [creation/CI checks](docs/database-creation.md) and [C05 evidence](docs/maintenance/c05-ci-database-acceptance.md). The current schema-contract CI job exercises this creator on MariaDB 11.8.9. Reviewed historical fixtures and actual package acceptance are separate; see [v1.5.0 acceptance](docs/testing/activity-14-release-acceptance.md).

The [standard CI workflow](.github/workflows/ci.yml) retains eight jobs covering isolated features, disposable greenhouse database, lifecycle/transactions/history/photo recovery (including HTTP and Chromium), Linux paired recovery, the separate 10.11 to 11.8 standby restore fixture, Linux ARM64 build/publish, schema contract and Windows package validation. Current MariaDB service images are 11.8.9; the Windows package runtime is 11.8.9. The [governance workflow](.github/workflows/governance.yml) adds the three required governance jobs. Read [testing evidence](docs/testing-evidence.md) for the maintained inventory and scope. The manual historical Linux workflow remains separate from ordinary CI. Cross-publishing is not Pi hardware validation; actual release acceptance and operational approval remain separate.

## Pull requests

For deployment-affecting work, update the [upgrade checklist](docs/upgrade-checklist.md) and the relevant authoritative platform procedures in the same change. Record applicable Windows/Linux steps, exact migration names, changed settings/defaults, configuration timing and failure/recovery instructions. Preserve the earlier C01-C20 checklist as historical evidence; do not add new work to its closed coverage table. Pending design must stay visibly pending. Before release, retain a revision-specific checklist and private machine acceptance record; the eventual tracking tool is not yet selected.

Describe the concrete problem and resulting behaviour, operational/compatibility effects, docs updated and checks actually run with their limits. Include new migrations and generated exports for DB changes. Review licences for dependency/distribution changes. Require appropriate CI and local checks; do not describe planned safeguards or unrun tests as completed. Keep credentials, private data, local uploads and unrelated generated changes out of the contribution.

## C15/C19 photo policy and recovery checks

`tests/DevelopmentNative.Checks` now references the real Web project and includes synthetic orientation/GPS/XMP/ICC/alpha fixtures, pair-publish failure and transaction/recovery fault checks. Run its existing native check command with the restored supported libvips runtime. It executes 611 policy assertions and 32 recovery assertions plus the original save/decode round trip. Fixtures are generated test images with synthetic metadata, not collection photos.

The lifecycle database runner now runs `PhotoConsistency.Checks.py` before the existing C11–C14 scenarios on both upgraded and schema-only fresh fixtures. Its 19 scenarios include plant/taxon rollback, caller-preserving taxon SQL, readiness failures, private/read-only recovery reporting and a synthetic paired SQL-and-upload archive restore. Together the suites execute 168 SQL/HTTP scenarios. Use only the runner's disposable database server contract; never point these failure-injection checks at a collection. Linux CI installs libvips-tools for actual native processing. Controlled native dependency/commit/rollback faults are not proof of a physical crash or every supported runtime. See [policy and recovery](docs/photo-handling.md) and [evidence](docs/maintenance/c15-c19-photo-handling.md).

## C18 installer acceptance

Run `tests/InstallerUpgrade.Checks/Policy.Checks.ps1` on Windows PowerShell 5.1 and PowerShell 7, `Installer.Checks.ps1` with Inno Setup, and `Database.Checks.ps1` with the isolated Windows MariaDB runtime. Build the Release launcher before `Build.Checks.ps1`. Pass `-InnoCompiler <absolute-ISCC-path>` where needed. These use generated temporary roots, synthetic data and an unrelated per-user installer identity; never run experiments against an installed collection. Fixture installers substitute process enumeration, with the strict production decisions tested on controlled rows. Native sharing locks, ZIP verification, actual fixture install/upgrade/uninstall and real database recovery are exercised separately.

`scripts/build-windows-installer.ps1` rejects stale/missing packaged helpers and records the actual produced artifact checksum/signature in `.evidence.json`; `-RequireValidSignature` enforces a signed-release requirement without signing. The Windows package CI job compiles the production artifact and retains this report. Source/local fixtures still require representative old-release, full administrator installer and real-machine acceptance. See [C18 recovery](docs/windows-installer-recovery.md) and [validation evidence](docs/maintenance/c18-installer-upgrades.md).

## C20 reproducible feature checks

Run `python scripts/run-feature-checks.py` with .NET 8/Python 3 available. This runs the curated isolated feature set, strips inherited optional database/benchmark settings, retains logs plus revision/source/environment/command/result JSON under ignored `artifacts/feature-checks/`, and fails if any selected check fails. It does not read private `.env`. `python tests/FeatureEvidence.Checks/checks.py` validates reporting and isolation behavior.

CI separately runs `python scripts/run-feature-checks.py --mode greenhouse-db` against a new dedicated empty MariaDB service. Direct/manual integration now requires `GREENHOUSE_DISPOSABLE_INSTANCE=1` as well as `GREENHOUSE_TEST_CONNECTION` selecting 127.0.0.1:33317; all existing user schemas cause refusal before fixture SQL. No existing development or collection server is suitable. Benchmarks remain explicit direct-executable opt-in and are not enabled by the runner. Record actual results, not fixed historical test counts. See [procedure and inventory](docs/testing-evidence.md) and [C20 evidence](docs/maintenance/c20-reproducible-checks.md). No normal application setting/migration or user guide flow changes.
