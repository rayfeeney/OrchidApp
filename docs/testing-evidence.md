# Reproducible checks and release evidence

This document owns current test selection, execution boundaries and evidence requirements. The [current state](current-state.md) owns outstanding work; the [completed MariaDB 11.8 programme](testing/automated-testing-mariadb118-plan.md) and linked dated reports own historical acceptance. Review exact revision and environment for each new run rather than treating a previous pass as a current result.

Run from the source repository root with .NET 8 and Python 3 available. The selected checks are executable programs, not a conventional test-discovery suite. Their current assertions determine success; a historical number of checks is not a pass criterion.

## Governance checks

The [governance check suite](../tests/Governance.Checks/README.md) provides the thirteen approved structural, evidence, quality, syntax, dependency and security check areas. It is distinct from executable feature and recovery validation. The [governance programme](maintenance/development-governance-programme.md) records the measured baseline, approved exceptions and actual activation/acceptance status. Existing feature and platform jobs remain required. A passing structural or security scan cannot establish semantic correctness, safe deployment or complete security.

The active ruleset requires all eight standard CI jobs and three governance jobs. The workflow explicitly uses read-only repository contents permissions. CodeQL default setup runs independently; initial findings, owner dispositions and the open credential-storage review are recorded in the governance programme. Successful analysis is not proof that all findings are resolved.

Activity 07 validation at 20a308981292842657bbb5bc6f366bff3108a9ec: 18 existing regression tests and 40 targeted enforcement probes passed on the DEV PC (including the actual pinned scanner on a synthetic history). DG-07-F01 adds two regressions for the standalone feature-check runner's documentation impact route; all 20 passed after correction. The [programme](maintenance/development-governance-programme.md#activity-07---independent-validation-and-correction-dg-07-f01) records the scenario results, limits and the actual hosted control readback. This is governance validation, not a new application release or operational test.

Activity 07 final acceptance: [PR #422](https://github.com/rayfeeney/OrchidApp/pull/422) passed all 17 checks at 8d65e80a5aaaee8201dc0bd4f9f28626622f1453. At merged revision 8476f3da907f061d490b68f0fea3f030279db1ea, CI 52149583088, Governance 52149583074 and CodeQL 52149582845 passed. The first post-merge governance attempt blocked CHK-07 during analyzer verification after all 14 builds passed; the failed-job rerun passed without repository or control changes. Cause unconfirmed; underlying command log was not retained by the workflow. See [Activity 07 closure](maintenance/development-governance-programme.md#activity-07-closure-27-december-2026) for exact scope and limitations. Activity 08 does not repeat earlier release or operational acceptance; its own applicable local and hosted checks remain required.

## Default feature checks

```powershell
python scripts/run-feature-checks.py
```

This runs the Release configuration of RichNotes, Navigation, NameSearch, EnvironmentSummary, GreenhouseCharts, SchemaBaseline, MigrationHistory and DevelopmentConfiguration checks, continuing independent checks after a failure. EnvironmentSummary uses a temporary local HTTP server and simulated platform policy; it requires loopback networking but no database or physical ARM device. These fixtures do not start the normal application or read its private development `.env`.

Each run creates a unique directory under `artifacts/feature-checks/`, ignored by Git. `--output <directory>` selects a different parent; existing run directories are never replaced. `--timeout <seconds>` bounds each check executable, default 600. A failed check, launch failure, timeout or invalid database configuration yields a nonzero runner exit code. Failures are retained rather than converted to passes. Child-process timeouts do not certify resource cleanup; inspect retained logs and temporary fixture processes if a timeout occurs.

The runner removes inherited GREENHOUSE, MARIADB and MYSQL optional-test settings from child processes. Thus default feature checks cannot silently turn into database or dense benchmark runs. It does not load `.env`, enable monitoring, supply normal app credentials or forward arbitrary executable arguments.

## Disposable greenhouse database integration

CI uses its own new MariaDB 11.8.9 service on loopback port 33317, separate from every other database job. Locally, provision a new empty disposable MariaDB 11.8 server on that port; record the actual patch version. Do not use the development server selected by `.env` or a collection server. The fixture owns the fixed schemas `orchids` and `EnergyMonitoring`; those names are synthetic monitoring fixture inputs, not deployment defaults. This fixture is deliberately separate from canonical application database creation and does not initialise a normal installation.

Explicitly supply `GREENHOUSE_TEST_CONNECTION` for that disposable server and `GREENHOUSE_DISPOSABLE_INSTANCE=1` in the test process environment, then run:

```powershell
python scripts/run-feature-checks.py --mode greenhouse-db
```

The connection must select 127.0.0.1:33317. Before any fixture SQL, the executable refuses every pre-existing user schema, including an old fixture or a bootstrap `test` schema. Use a new empty server for each run; do not delete existing data to make a chosen server pass. The executable opens its setup connection without a default database, then explicitly selects the created fixture `orchids` for EF queries. It reports actual server version in its log. No schemas are automatically dropped by the runner. Destroy only the disposable server you created after retaining evidence.

This mode executes only real SQL summary, aggregate, mapping, tariff, performance and net-cost fixtures. Isolated calculation/cache/policy checks run separately in the default feature mode and are not repeated here. It does not create live monitoring feeds or certify collector grants. Direct execution with a connection selects the same database-only path and instance confirmation/empty-server guards. Preview arguments require an isolated process with the connection cleared; database-plus-preview combinations are refused before setup. Clear optional variables after direct manual testing.

## Evidence contents

`report.json` records UTC start/end, selected mode, exact argument arrays, per-executable exit/status/duration, log filenames and SHA-256 hashes, OS/architecture, Python, .NET SDK and installed runtimes. It records Git HEAD and tracked working-tree status when the source root is a Git checkout. A source fingerprint covers the stated source extensions under src/tests/scripts/database/.github plus root build metadata, excluding build outputs and appsettings/private configuration. This fingerprint supplements revision identity; it is not a full release package hash or proof of a clean checkout. An extracted source mirror records revision/status as `unavailable`; never invent a revision for it.

Individual logs retain actual assertion summaries and the MariaDB version for integration. Counts are observations for that run, not frozen expected totals. The JSON does not dump environment variables or connection strings. Logs may still contain machine paths or test diagnostics; inspect before sharing. Keep release package hashes/signing evidence, source revision, these reports and the completed [platform upgrade record](upgrade-checklist.md) together.

For a successful greenhouse executable, `modeEvidence` additionally requires all three suite labels for the selected mode and rejects labels from the other mode. Missing or mixed mode evidence makes the report fail even on process exit code zero. This prevents duplicated or incorrectly selected execution without running the suites a second time. See [CHAT-R04 measured validation](maintenance/ci-greenhouse-modes.md).

GitHub CI uploads the feature and greenhouse database evidence even when their run fails. Checkout/runtime setup failures can prevent report creation; a missing artifact is an error, not successful evidence. Existing database, backup, native-photo and installer jobs retain their own logs/artifacts and must also pass; these reports do not replace them.

## Current test inventory and boundaries

At the Activity 06 source baseline (a7e759af9abad3858ab224ff53398a2c637adc46), Git tracks 124 files across 21 test suite directories. File/directory counts are inventory observations, not case counts. The [standard CI workflow](../.github/workflows/ci.yml) owns the eight standard job names and invocation details; the [governance workflow](../.github/workflows/governance.yml) owns the three governance jobs. Current MariaDB service containers use 11.8.9. The cross-version standby job deliberately owns a historical 10.11.14 source and separate 11.8 target; Windows packaging uses 11.8.9.

| Standard CI job | Coverage / owner entry points | Boundary |
| --- | --- | --- |
| Isolated feature checks and evidence | Eight default feature executables; FeatureEvidence, historical pure/operational policy and packaging checks | No actual historical specimen restore in this job |
| Disposable greenhouse database checks | Explicit empty-server greenhouse-db mode | Synthetic monitoring only; no live collection, feeds or sensor values |
| Lifecycle closure, transactions, history and photo recovery | LifecycleClosure Database.Checks.ps1 with SharedBrowser, upgraded and schema-only SQL/HTTP/Chromium fixtures | Failure injection only in owned disposable databases |
| Linux paired backup and recovery | LinuxBackup policy/backup/restoration, standby coordination and retention, takeover and isolation checks | Does not certify live service schedules or provider delivery |
| Isolated MariaDB 10.11 to 11.8 standby data restore | Owned cross-version native fixture, real restore and partial-DDL recovery | Data-stage success is not installed application acceptance |
| Build (linux-arm64) | Locked restore/build/publish, development configuration, photo deletion/native photo, baseline and migration policy | Cross-publish is not native Pi acceptance |
| Schema contract validation | Production schema-only creation/seeds/export drift, future-upgrade and migration runner checks | Not a replay of all historical DDL or live collection recovery |
| Windows package validation | Configuration/native photo, source capture, backup/restore/retention, package, installer policy and actual isolated fixture installers/recovery, signing evidence | Separate production package and representative historical installed acceptance required |

| Governance CI job | Coverage |
| --- | --- |
| Governance structure and evidence | Approved structural/PR/documentation routing checks and checker regression tests |
| Governance dependency and quality | Managed/Python dependency inventories and compiler/analyzer/style evidence |
| Governance secret detection | Merge-aware history scan against exact approved metadata-only exceptions |

### Test suite directory index

The following grouped inventory covers all 21 tracked directories. Use the actual workflow or linked contribution/README commands and prerequisites, not a blanket execution of every file.

| Suites (under tests/) | Selection and scope |
| --- | --- |
| RichNotes.Checks, Navigation.Checks, NameSearch.Checks, EnvironmentSummary.Checks, GreenhouseCharts.Checks | Default feature runner; greenhouse database mode is separate. Dense benchmark is direct greenhouse executable only with disposable connection/confirmation and GREENHOUSE_BENCHMARK=1; not run by default CI. |
| SchemaBaseline.Checks, MigrationHistory.Checks | Default policy executables plus disposable database and tool/runner checks; see [database creation](database-creation.md) and [migration runners](migration-runners.md). |
| DevelopmentConfiguration.Checks, DevelopmentSetup.Checks, DevelopmentNative.Checks, PhotoDeletion.Checks | Development configuration, update/export/hook behavior, native photo and storage policies; [developer setup](development-setup.md) and [photo contract](photo-handling.md). |
| FeatureEvidence.Checks | Evidence-runner failure/mode/isolation policy, separate from actual executable outcomes. |
| LifecycleClosure.Checks, SharedBrowser.Checks | Disposable SQL/HTTP lifecycle, photo recovery, history, validation and shared Chromium cases; [browser harness](../tests/SharedBrowser.Checks/README.md). |
| BackupRestore.Checks, InstallerUpgrade.Checks | Windows backup/restore and installer tests using isolated fixtures; [Windows recovery contract](windows-installer-recovery.md). |
| LinuxBackup.Checks | Paired backup, nightly/standby policy, cross-version restore, guarded application rehearsal and takeover. Optional nightly_native_windows.py specifically requires installed Windows MariaDB 10.11 tools in its fixed Program Files path, creates an owned pipe-only fixture and accepts no live endpoint. It is a historical/native fixture, not the current Windows packaged 11.8 runtime test. Do not change the fixture pin here. |
| HistoricalUpgrade.Checks | Pure checks in standard CI; explicit manual historical workflow for exact approved specimen, database adoption, ARM64 packages and recovery; [harness](../tests/HistoricalUpgrade.Checks/README.md). |
| LinuxAcceptance.Checks, WindowsSandbox.Checks | Separate dedicated guest/package acceptance; [Linux](../tests/LinuxAcceptance.Checks/README.md) and [Windows](../tests/WindowsSandbox.Checks/README.md). |
| Governance.Checks | Thirteen governance areas, exact baseline matching and checker regression checks; [suite](../tests/Governance.Checks/README.md). |

### Manual and installed acceptance boundaries

The [manual historical workflow](../.github/workflows/historical-linux-preflight.yml) uses the exact published frozen specimen and reviewed admission contract. Its full extended run [40777537302](https://github.com/rayfeeney/OrchidApp/actions/runs/40777537302) passed on the identical merged source tree of its historical delivery. See [scope](historical-linux-upgrade.md) and [phase results](maintenance/historical-linux-application-recovery.md). The separate guarded operational adoption fixture verifies the core/native transport, interruption and ledger preservation; systemd is adapted within the container. Activity 05 updated workflow action versions but did not execute a fresh manual historical run. Do not count automatic CI as that run.

| Environment or evidence | Accepted scope / limit |
| --- | --- |
| Windows Sandbox | Actual unsigned v1.5.0 installer clean/independent restore and v1.4.0/10.11.16 to v1.5.0/11.8.9 upgrade/offline rollback in [Activity 14](testing/activity-14-release-acceptance.md); earlier Windows origins and provider paths not inferred. |
| Debian 12 x64 Hyper-V guest | Historical 10.11.19 baseline; real systemd and paired fixture checks, not ARM64 or current target acceptance. |
| Debian 13 x64 Hyper-V guest | 11.8.9 target and repeat evidence in [Activity 11](testing/activity-11-repeat.md), with real systemd and local isolated browser/backup fixtures. |
| ARM64 emulation | Exact reviewed historical 10.11.14 adoption and 11.8.9 upgrade with matching release/package evidence in Activities 12/14; not native hardware or actual service/provider acceptance. |
| Native Raspberry Pi 5 | Activity 14 exact ARM64 release package, isolated Debian 13 SD boot and fresh test database on 11.8.6; readiness, plant/photo actions and restart passed. Native historical migration, operational standby upgrade and provider delivery outside that run. |
| Operational installations | Prior owner-run Pi backup/standby/takeover evidence is dated and scoped. New live deployment, recovery and provider/scheduler acceptance require separate owner approval and per-machine records. |

Activity 05 closure: all eight standard CI jobs, three governance jobs, CodeQL and Dependency Graph passed on merged commit a7e759af9abad3858ab224ff53398a2c637adc46. Refer to the [governance programme](maintenance/development-governance-programme.md) for exact runs and approved exceptions. This is source baseline evidence, not an Activity 06 test run.

Successful domain-unavailable chart results are deliberately cached until expiry, preserving null/gap values. Exceptions propagate and do not poison the cache. Separate tests exercise these behaviors and recovery after expiry. Current owner procedures remain in [monitoring](local-installation/greenhouse-monitoring.md); C20 changes no feature gate, cache setting or production query.

See [C20 implementation evidence](maintenance/c20-reproducible-checks.md) for the original delivery measurements.

### Shared browser acceptance

The shared Playwright suite exercises readiness, plant workflows, validation and large JPEG/HEIC uploads in Chromium against disposable lifecycle fixtures. See the [runner, prerequisites and installed-platform handoff](../tests/SharedBrowser.Checks/README.md).

### Windows Sandbox release acceptance

The [Windows Sandbox harness](../tests/WindowsSandbox.Checks/README.md) stages checksum-pinned Windows release inputs and runs the published package and launcher against isolated data. The fixture-installer CI and packaged Sandbox evidence are recorded separately.

## Dated earlier evidence

The following preserves specific prior operational and candidate observations. Pending statements in earlier linked reports refer to those runs, not the present release status. For current acceptance refer to the environment table above and dated [release acceptance](testing/activity-14-release-acceptance.md).

On 28 November 2026, the Activity 10 Windows candidate passed all 80 packaged backup/restore database checks and all nine installer snapshot recovery checks on the pinned MariaDB 11.8.9 runtime. Canonical schema creation and the fixture queries consume SQL rows on stdout separately from client diagnostics on stderr. Nonzero client exits still fail with diagnostics. The installer snapshot suite tests recovery on a single engine version. The existing-installation 10.11-to-11.8 package exercise remains separate.
A controlled MariaDB 11.8.9 comparison reproduced the concurrent plant-location edit and removal errors and the ended caller transaction with snapshot isolation enabled. The existing assertions passed when the fixture used the prior locking-read behavior. The web application applies the setting per MariaDB 11.8 connection, including after pool reset. Direct SQL lifecycle checks select the same session setting. The local pooled connection probe confirmed the setting on synchronous and asynchronous opens, unchanged collation and an unchanged server default. Evidence is under `dist/activity10-session-compatibility/`.


Pi 1's 15 November abandoned-lock incident adds real POSIX contention,
SIGKILL-release and main-process SIGHUP-unwind cases to nightly_checks.py
(26 cases; three POSIX cases skipped on Windows). These synthetic children never
touch live databases/cloud/credentials. Legacy locks remain refused/preserved;
startup reporting retains the safe lock cause. All eight code CI jobs passed
2e60940 (run 43698805573), all 26 cases passed on Pi 1, and a supervised full
cloud backup/SUCCESS receipt/healthy enabled timers passed. Exact source/target
evidence is tracked in [the lock incident](maintenance/pi1-nightly-lock-recovery.md).

Pi 2 standby acceptance includes policy suites under `tests/LinuxBackup.Checks`,
the native isolated 10.11-to-11.8 fixture and actual owner-run Pi evidence. All
eight jobs passed 729babe (run 43631970740); the scheduled new-set restore, Gmail
reports and live two-set retention also passed. New `standby_takeover_checks.py`
covers fencing before activation, refresh blocking, fixed-loopback policy,
new-write release refusal, cleanup refusal, repeated Ctrl+C handling and exact
interrupted token checks. All eight jobs passed deployed ec6ebdb, run 43653464759;
native fixture also asserts actual server session isolation. Installed writable
rehearsal passed through explicit finish with 758 media hashes, two starts and
accepted pointer unchanged; bounded cleanup/resumed timers passed. The generic
interactive finishing failure is retained as a limitation with verified recovery.
See [machine evidence](maintenance/pi2-standby-preparation.md)
and the [takeover procedure](user-guides/linux/pi2-manual-takeover.md).

The Pi 1 operational adoption candidate adds `python tests/HistoricalUpgrade.Checks/live_adoption_checks.py` (normal CI) and a separate owned restore using `preflight.py --adopt-and-migrate --operational-adoption-checks --specimen <verified-review-asset>` (manual historical workflow). The latter checks the new core, native transport, preserved ledger and canonical forward migrations; systemd is adapted inside the container. See [candidate evidence and remaining Linux/recovery acceptance](maintenance/pi130-operational-adoption.md). Prior fixture or package results do not count as this candidate's integration acceptance.
