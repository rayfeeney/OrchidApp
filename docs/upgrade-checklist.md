# Windows and Linux release and upgrade checklist

Use this checklist for each release and each installed-machine upgrade. It is a cross-platform acceptance record, not a replacement for the detailed platform procedures. Follow [CONTRIBUTING](../CONTRIBUTING.md#release-and-deployment-acceptance) and [current state](current-state.md). Release approval and live deployment approval are separate.

C01-C20 source changes are complete. The former checklist, including its specific maintenance actions, historical Pi operational evidence and contemporaneous pending statements, is retained in the [historical C01-C20 checklist](history/upgrade-checklist-c01-c20-before-v1.5.0-reconciliation.md). Do not treat earlier pending statements as current status or earlier ticks as acceptance of a new release/machine.

## Release preparation (both platforms)

- [ ] Identify the approved source revision, old/new versions, supported upgrade origins, affected platforms, database/runtime requirements, dependencies and relevant configuration changes. Record exclusions and obtain owner approval.
- [ ] Review [release notes](../RELEASE_NOTES.md), [testing evidence](testing-evidence.md), relevant platform contracts and the [documentation map](documentation-map.md); reconcile technical documentation and all affected user guides before acceptance.
- [ ] Build complete actual artifacts from the approved clean source revision using .NET 8 and the existing packaging process. Record filenames, sizes, SHA-256 hashes and, for Windows, actual signing status. Preserve compatible prior application/installer and recovery material.
- [ ] Review applicable feature, schema/migration, lifecycle, native-photo, backup/recovery, dependency/security, governance and package CI results. Retain exact revision/environment/commands/results and failures or unexecuted checks. Run applicable isolated acceptance on the actual release artifacts; CI alone is not installed acceptance. Use disposable fixtures only for destructive, mutation and recovery tests.
- [ ] Verify new database creation using canonical schema and required seeds, not migration replay; verify applicable historical upgrade/migration and rollback separately. Review exact migration plan, baseline/checksums and compatible runtime versions. See [creation contract](database-creation.md) and [migration runners](migration-runners.md).
- [ ] Obtain explicit owner release acceptance before publication. Obtain separate approval before modifying an operational installation.

## Windows: installed-machine upgrade

Follow the [Windows upgrade contract](windows-upgrade-contract.md), [installer recovery](windows-installer-recovery.md) and [normal backup/restore format](windows-backup-format.md).

### Before installing

- [ ] Record existing app, engine, collection, uploads, settings and recovery locations privately. Verify a recoverable backup and separate off-computer copy; preserve compatible prior installer/application/configuration. SQL-only backup is insufficient.
- [ ] Close OrchidApp and other writers; identify and resolve pending recovery state before setup. Do not manually combine or overwrite ambiguous legacy or ProgramData data.
- [ ] Use the complete approved installer, not a source or ordinary ZIP over Program Files. Verify package identity and signing status against the release record.

### Install and first start

- [ ] Confirm the installer creates and verifies its mandatory offline pre-install snapshot before replacing files, even for an app-only upgrade. Keep the normal off-computer backup as well. Preserve the snapshot until acceptance; it is not a normal launcher Restore ZIP and is not automatically pruned.
- [ ] Allow the normal installer/launcher route to upgrade or adopt the verified collection and apply applicable migrations through the controlled Desktop policy. Do not also run a manual migration or fresh creation over existing data. If a legacy source is selected, preserve the original and safety archive, and stop on ambiguity.
- [ ] If setup or migration fails, preserve the archive/log/staging and follow the installer recovery procedure. Do not clear recovery markers, rewrite migration history or assume downgrading binaries recovers the database.

### Verify before returning to use

- [ ] Confirm expected version/engine, launcher and web readiness, preserved settings, collection records, photos and thumbnails. Verify save/reopen and restart with appropriate approved test data. Review native image runtime and [photo handling](photo-handling.md) including recovery-journal policy.
- [ ] Verify backup creation, configured destinations, retention and restore to an isolated installation. Preserve the previous version and backups until accepted. Confirm monitoring remains disabled on Windows.
- [ ] Record actual outcome, any remaining limitations and owner acceptance in the per-upgrade record.

## Linux/Pi: installed-machine upgrade

Follow the [Linux installation and upgrade procedure](user-guides/linux/installation-upgrade.md) for exact commands and [paired backup and restore runbook](user-guides/linux/OrchidApp-MariaDB-Backup-and-Restore-Runbook.md) for recovery. Raspberry Pis are operational/deployment environments; do not develop or make ad hoc source changes on them.

### 1. Stop writers and verify recovery

- [ ] Identify actual service accounts/units/timers, database endpoint and version, upload/app roots, external configuration, backup destination and recovery keys privately. Record prior service states and check available space.
- [ ] Stop the app and all applicable writers/schedulers as required by the guide. On general installations omit bespoke monitoring/importer units.
- [ ] Capture and verify a matching full pre-upgrade recovery set, including database, photos, configuration, compatible application and required service/grant information. Retain a verified off-device copy. Do not substitute a historical SQL dump plus today's uploads mirror. Confirm recovery can be exercised on an isolated supported environment.

### 2. Update source or select release artifact

- [ ] For routine Pi source upgrades, after backup and with writers stopped, verify a clean checkout and use the latest committed main from GitHub: `git fetch origin main`, then `git switch --detach origin/main`. Record the actual revision. Detached HEAD is intentional. Do not use an unreviewed local branch, release tag or ad hoc patch in this routine source workflow.
- [ ] If deploying an approved packaged release or undertaking an exact historical adoption/recovery, use its specified source/artifact and verify identity instead. Do not substitute arbitrary current source for the approved historical fixture or recovery set.

### 3. Migrate, publish and deploy

- [ ] If an engine change is required, follow its separately approved compatibility/recovery plan. Exact historical ledger adoption is separately guarded and must not be applied to an ordinary correctly baselined collection.
- [ ] Verify the intended existing database and securely supply explicit administration credentials. Run the canonical migration runner in PlanOnly mode; review the exact pending list, then apply once when required with writers stopped and verified backup available. Verify no remaining pending migrations. The runner does not automatically back up the database.
- [ ] Stop on migration failure or ambiguity. Preserve pending markers and evidence, investigate or restore through the reviewed recovery route; never clear a marker, edit historical checksums/ledger or run fresh schema creation over the collection.
- [ ] Use the guide's .NET 8 locked restore, framework-dependent ARM64 publish and guarded application replacement steps for routine source deployment. Keep the prior publish/rollback material; preserve external configuration and uploads. Verify runtime and native image dependencies.
- [ ] Preserve the applicable platform monitoring choice: disabled by default, only explicitly enabled on supported ARM/ARM64 Linux. If backup configuration, service units, accounts or provider change, reverify the exact invocation and protected-file/retention rules before relying on the schedule.

### 4. Start and verify

- [ ] Restore intended prior service and timer states; verify actual readiness endpoint, records, plant/taxon photos and thumbnails, appropriate save/upload/reopen and restart, storage permissions and native dependencies. Review any photo recovery warnings; stop writers and follow [photo recovery](photo-handling.md) rather than removing journals.
- [ ] Where enabled, verify monitoring summaries/charts and applicable importer; general installations must remain independent of them. Verify paired backup, exact remote read-back, capacity, retention and next scheduled run/notification where configured.
- [ ] On restore failure preserve input and RESTORE-PENDING.json. Data restored is not application acceptance; recover to a guarded isolated target before retrying. Retain pre-upgrade backups until owner acceptance.

## v1.5.0 MariaDB 11.8 release checklist

This release was accepted on 29 November 2026. [Activity 14](testing/activity-14-release-acceptance.md) owns the exact approved source, package identities, signing status and actual acceptance evidence; [Activity 12](testing/activity-12-upgrade.md) owns preceding upgrade/rollback evidence.

- Windows: approved installer bundles MariaDB 11.8.9. The isolated historical v1.4.0/10.11.16 upgrade and independent offline rollback, separate clean install and restore passed within the recorded scope; installer was unsigned.
- Linux: the exact reviewed historical fixture was adopted on 10.11 before upgrading to 11.8.9 and applying four migrations under ARM64 emulation. Native isolated Pi testing on MariaDB 11.8.6 verified fresh application deployment and restart, not a native historical engine migration or operational standby/provider acceptance.
- For an actual machine follow the platform checklist above and the [separate historical adoption procedure](user-guides/linux/installation-upgrade.md#historical-pi-1-v130-ledger-adoption) only for its exact reviewed path. The [historical fixture contract](../tests/HistoricalUpgrade.Checks/legacy-adoption.json) is test evidence, not a general database migration plan. Earlier Windows upgrade origins remain outside the accepted scope.

## Per-upgrade completion record

Keep a completed copy privately for each machine. Do not put passwords/connection strings or live machine data in the public repository. Mark inapplicable steps with a reason; preserve failures, blocked/not-run cases, recovery decisions and untested limits, not as passes.

| Record | Value/evidence |
| --- | --- |
| Machine / platform / operator / deployment approval | |
| Old/new application and engine versions / exact commit | |
| Artifact name, size, SHA-256, signing status / source revision | |
| Approved supported upgrade origin and included changes | |
| Checklist revision and inapplicable steps with reasons | |
| Verified pre-upgrade backup and off-device recovery reference | |
| Exact planned/applied migrations, final ledger status and result | |
| Settings, service/schedule changes and prior states | |
| Readiness, records, photos, lifecycle, save/reopen, restart and monitoring acceptance | |
| Backup/read-back / isolated restore / scheduled-run evidence | |
| Failures, pending markers and recovery decision | |
| Remaining limitations, acceptance decision, date and owner | |

## Historical maintenance references

The following headings preserve existing incoming links to the detailed archived actions. They are not additional mandatory migrations or setup tasks.

### MySqlConnector security update

See [security maintenance evidence](maintenance/mysqlconnector-security.md) and the [original deployment actions](history/upgrade-checklist-c01-c20-before-v1.5.0-reconciliation.md#mysqlconnector-security-update). For a new release verify current dependency/CI evidence and the complete compatible package.

### CHAT-R01–R03 plant-event message correction

See [validation message evidence](maintenance/event-validation-messages.md) and the [original acceptance actions](history/upgrade-checklist-c01-c20-before-v1.5.0-reconciliation.md#chat-r01r03-plant-event-message-correction).

### CHAT-R04 greenhouse CI deduplication

See [CI mode evidence](maintenance/ci-greenhouse-modes.md) and the [original evidence actions](history/upgrade-checklist-c01-c20-before-v1.5.0-reconciliation.md#chat-r04-greenhouse-ci-deduplication). This is test/evidence maintenance, not an operator migration.
