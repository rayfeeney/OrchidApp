# Documentation ownership

Use one current owner for each subject. Other documents link to that owner rather than repeating its detailed procedure.

| Subject | Current owner | Related material |
| --- | --- | --- |
| Mandatory human and AI-assisted development rules | [AGENTS.md](../AGENTS.md) | [Contribution process](../CONTRIBUTING.md) |
| Development procedure, standards and acceptance | [CONTRIBUTING.md](../CONTRIBUTING.md) | [Pull request template](../.github/pull_request_template.md) |
| Governance decisions and programme evidence | [Governance programme](maintenance/development-governance-programme.md) | [Checker suite](../tests/Governance.Checks/README.md); current state owns outstanding work |
| Current release, status and outstanding work | [Current state](current-state.md) | [Release notes](../RELEASE_NOTES.md); [exact v1.5.0 acceptance](testing/activity-14-release-acceptance.md) |
| Project overview | [README](../README.md) | [Documentation index](index.md) routes readers |
| Documentation navigation | [Index](index.md) | This map owns document impact routing |
| Development machine and first run | [Developer setup](development-setup.md) | [C16 evidence](maintenance/c16-developer-setup.md) |
| Architecture | [Architecture](architecture.md) | [Temporal design](temporal-design.md) owns lifecycle and event rules |
| Lifecycle, temporal rules and event ordering | [Temporal design](temporal-design.md) | [C11](maintenance/c11-manual-closure.md), [C12](maintenance/c12-ended-plant-policy.md), [C13](maintenance/c13-structural-transactions.md), [C14](maintenance/c14-history-ordering.md), [validation-message evidence](maintenance/event-validation-messages.md) |
| Fresh schema creation and future migration baseline | [Database creation](database-creation.md) | [C01/C02 evidence](maintenance/c01-c02-schema-baseline.md) and [C05 CI evidence](maintenance/c05-ci-database-acceptance.md) |
| Later migration execution and incomplete markers | [Migration runners](migration-runners.md) | [C04 evidence](maintenance/c04-migration-runners.md) |
| Reproducible checks, evidence and environment boundaries | [Testing evidence](testing-evidence.md) | [C20 measurements](maintenance/c20-reproducible-checks.md), [completed MariaDB 11.8 programme](testing/automated-testing-mariadb118-plan.md) |
| Historical Linux fixture package/application/recovery contract | [Historical Linux acceptance](historical-linux-upgrade.md) | Exact isolated specimens and linked evidence; not normal deployment or native/operational acceptance |
| Cross-platform release and per-machine upgrade acceptance | [Release and upgrade checklist](upgrade-checklist.md) | Detailed platform owners below; [earlier C01-C20 checklist](history/upgrade-checklist-c01-c20-before-v1.5.0-reconciliation.md) is superseded |
| Windows layout, migration and installer boundary | [Windows upgrade contract](windows-upgrade-contract.md) | [C10 evidence](maintenance/c10-migration-reconciliation.md); Windows 01/02 guides |
| Installer snapshot, recovery and signing evidence | [Windows installer recovery](windows-installer-recovery.md) | [C18 evidence](maintenance/c18-installer-upgrades.md) |
| Windows backup source/format, retention and interrupted restore | [Windows backup format](windows-backup-format.md) | [C06/C07](maintenance/c06-c07-backup-source-and-format.md), [C08](maintenance/c08-restore-recovery.md), [C09](maintenance/c09-backup-retention.md); Windows 04/05 guides |
| Linux installation, upgrades and full pre-upgrade recovery | [Linux installation](user-guides/linux/installation-upgrade.md) | [Capture](user-guides/linux/installation-upgrade.md#2-back-up-and-verify-recovery), [rollback](user-guides/linux/installation-upgrade.md#recover-a-pre-upgrade-archive) |
| Exact Pi 1 v1.3.0 operational ledger adoption | [Linux adoption procedure](user-guides/linux/installation-upgrade.md#historical-pi-1-v130-ledger-adoption) | [Implementation and limits](maintenance/pi130-operational-adoption.md) |
| Routine Linux paired data backup and restore | [Runbook](user-guides/linux/OrchidApp-MariaDB-Backup-and-Restore-Runbook.md) | [C17 evidence](maintenance/c17-linux-paired-backup.md); separate from full pre-upgrade rollback |
| Owner's opt-in Pi 1 multi-database backup and email | [Block 1 operator guide](user-guides/linux/nightly-multi-database-backup.md) | [Installed evidence](maintenance/pi1-nightly-backup-block1.md), [dated lock repair](maintenance/pi1-nightly-lock-recovery.md); independent format |
| Owner's Pi 2 nightly standby restore | [Block 2 operator guide](user-guides/linux/nightly-standby-restore.md) | [14 November installed evidence](maintenance/pi2-standby-preparation.md); completed scoped rehearsal and refresh/retention, no new operational acceptance claimed |
| Owner's Pi 2 manual takeover and writable rehearsal | [Takeover runbook](user-guides/linux/pi2-manual-takeover.md) | Fencing, protection, private access and guarded release; no production cutover claimed |
| Monitoring activation and isolation | [Platform policy](environment-summary-platform.md) | [Owner-only monitoring](local-installation/greenhouse-monitoring.md) owns bespoke configuration and calculations |
| Photo processing, removal, readiness and recovery | [Photo handling](photo-handling.md) | [C15/C19](maintenance/c15-c19-photo-handling.md), [mobile photo evidence](maintenance/win-photo-02.md), [earlier deletion evidence](maintenance/plant-photo-deletion.md) |
| Shared application workflow and platform-specific setup/recovery | [Seven Word guides in the user-guide index](index.md#install-and-protect-data) | Windows 03 and Linux 02 share plant workflow wording; platform launch, file picker and support details differ |
| Formatted notes | [Rich notes](rich-notes.md) | Shared user guides |
| Return navigation | [Navigation](navigation.md) | Shared user guides |
| Botanical and active-plant search | [Name search](name-search.md) | Shared user guides |
| Browser client setup | [iOS](user-guides/ios/home-screen-web-app.md) and [macOS](user-guides/macos/safari-web-app.md) | Distinct client platforms, not standalone server installs |
| Release history | [Release notes](../RELEASE_NOTES.md) | [Changelog](../CHANGELOG.md), [history](history/index.md) |
| Superseded instructions and dated evidence | [History index](history/index.md) | [Archived C01-C20 backlog](history/code-change-backlog.md); maintenance evidence retained at stable linked paths |

## Documentation impact routing

Identify candidate document owners before implementation. This table supports, but does not replace, technical review. Follow the [mandatory dispositions and validation](../CONTRIBUTING.md#documentation-impact-and-maintenance). Review other applicable documents and incoming links where behaviour crosses subject boundaries.

| Changed area or path | Candidate authoritative documents |
| --- | --- |
| Governance / contribution / GitHub configuration | [Rules](../AGENTS.md), [contribution process](../CONTRIBUTING.md), this map, [index](index.md), [current state](current-state.md) and applicable programme record |
| Web services, Razor pages/components and static UI | [Architecture](architecture.md), applicable [navigation](navigation.md), [temporal design](temporal-design.md), [rich notes](rich-notes.md), [search](name-search.md), [photo handling](photo-handling.md), [user-guide index](index.md#install-and-protect-data) |
| Database scripts, schema, migrations, EF Core and SQL operations | [Creation](database-creation.md), [migration runners](migration-runners.md), [architecture](architecture.md), [temporal design](temporal-design.md), [upgrade checklist](upgrade-checklist.md) |
| Dependencies, project files, runtime tools, settings and development scripts | [Developer setup](development-setup.md), [architecture](architecture.md), [contribution standards](../CONTRIBUTING.md), [test inventory](testing-evidence.md), [Windows upgrade](windows-upgrade-contract.md), [Linux installation](user-guides/linux/installation-upgrade.md), [notices](../THIRD_PARTY_NOTICES.md) |
| Launcher, Windows packaging and installer | [Windows upgrade](windows-upgrade-contract.md), [installer recovery](windows-installer-recovery.md), [Windows backup format](windows-backup-format.md), [upgrade checklist](upgrade-checklist.md), [Windows guides](user-guides/windows/) |
| Linux deployment, infrastructure, backup and standby | [Linux installation](user-guides/linux/installation-upgrade.md), [paired recovery](user-guides/linux/OrchidApp-MariaDB-Backup-and-Restore-Runbook.md), applicable [nightly backup](user-guides/linux/nightly-multi-database-backup.md), [standby](user-guides/linux/nightly-standby-restore.md), [takeover](user-guides/linux/pi2-manual-takeover.md), [upgrade checklist](upgrade-checklist.md) |
| Monitoring / environment importer | [Monitoring isolation](environment-summary-platform.md), [owner monitoring](local-installation/greenhouse-monitoring.md), applicable backup/standby contracts |
| Tests, fixtures, CI and acceptance tooling | [Test inventory](testing-evidence.md), [contribution process](../CONTRIBUTING.md), affected suite README and applicable programme/evidence record |
| Release version, package or operational workflow | [Release notes](../RELEASE_NOTES.md), [current state](current-state.md), [upgrade checklist](upgrade-checklist.md), affected platform owners/guides and [README](../README.md) |

## Word guides and publication

The current user guides are maintained as .docx files. Matching editable Markdown sources are not present for all seven guides. Edit the Word originals, preserve useful illustrations, render and inspect all pages, and distribute PDFs only after checking the current version. Historic PDFs under history/releases/ remain fixed release snapshots. Do not change legal texts while updating descriptive third-party notice wording.

## Review and retirement

For a behaviour change, update the owner, its index entry and any affected platform guide. Check configuration names, code/script paths and acceptance steps. If implementation remains incomplete, describe the present limit and link its backlog ID. Move inapplicable/superseded docs to history, with a replacement pointer and corrected incoming links. Keep new change reports in docs/; retire them when their operating instructions are superseded, preserving evidence rather than silently rewriting recorded results.

Dated maintenance records document what was measured or implemented at that delivery stage. Their earlier pending statements, test commands and implementation descriptions must not override current owners or imply that validation has been repeated. Keep stable evidence paths when still referenced; classify them in the history index. Retire obsolete operating procedures into history, with explicit replacement links. The current state owns outstanding work and the checklist owns new release/per-machine acceptance.
