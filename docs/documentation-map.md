# Documentation ownership

Use one current owner for each subject. Other documents link to that owner rather than repeating its detailed procedure.

| Subject | Current owner | Related material |
| --- | --- | --- |
| Development governance and mandatory rules | [AGENTS.md](../AGENTS.md) | [Contribution process and standards](../CONTRIBUTING.md); [governance programme](maintenance/development-governance-programme.md) records decisions and delivery status |
| Development procedures, evidence and contribution standards | [CONTRIBUTING.md](../CONTRIBUTING.md) | [Pull request template](../.github/pull_request_template.md); technical subjects retain their owners below |
| Automated testing and MariaDB 11.8 programme | [Controlled programme](testing/automated-testing-mariadb118-plan.md) | Fixed scope, programme status, testing baselines and owner approval gates; existing technical contracts and testing evidence remain applicable |
| Pi 1 dead nightly-lock repair | [Incident/acceptance](maintenance/pi1-nightly-lock-recovery.md) | Kernel-lock/process-death tests, target deployment, supervised cloud backup/email and source timer/health acceptance passed |
| Pi 2 nightly standby restore | [Operator guide](user-guides/linux/nightly-standby-restore.md) | [Installed acceptance](maintenance/pi2-standby-preparation.md); scheduled restore/emails/live retention and writable rehearsal passed; timers resumed |
| Pi 2 manual takeover and writable rehearsal | [Takeover runbook](user-guides/linux/pi2-manual-takeover.md) | Accepted-data protection, fencing, private access and guarded unchanged release; writable rehearsal/explicit finish/cleanup passed; no live cutover claimed |
| Opt-in Pi 1 multi-database backup, OneDrive handoff and email | [Block 1](user-guides/linux/nightly-multi-database-backup.md) | [Installed evidence](maintenance/pi1-nightly-backup-block1.md); separate format; old backup/restore unchanged; Block 2 pending |
| Cross-platform upgrade actions and per-release completion | [C01–C20 upgrade checklist](upgrade-checklist.md) | Platform contracts/runbooks below; current state owns remaining acceptance |
| Current baseline, fixed acceptance work list and scope decisions | [Current state](current-state.md) | Archived backlog preserves completed C-item implementation detail; upgrade checklist owns platform actions |
| Project overview and starting links | [README](../README.md) | [Documentation index](index.md) |
| Development machine and first run | [Developer setup](development-setup.md) | [Contributing](../CONTRIBUTING.md), [C16 evidence](maintenance/c16-developer-setup.md) |
| Fresh schema creation and later migrations | [Database creation](database-creation.md) | [Architecture](architecture.md), contributor workflow, [C05 CI evidence](maintenance/c05-ci-database-acceptance.md) |
| Later migration execution and incomplete markers | [Migration runners](migration-runners.md) | [Creation contract](database-creation.md), [C04 evidence](maintenance/c04-migration-runners.md) |
| Historical Linux package/application/recovery checks | [Historical Linux acceptance](historical-linux-upgrade.md) | Fixture/privacy, structural adoption and package/actions/recovery evidence linked there; real Pi/systemd/provider/browser and Windows acceptance remain separate |
| Contribution and validation | [CONTRIBUTING](../CONTRIBUTING.md) | Feature check commands in feature guides |
| Reproducible feature check inventory and evidence | [Testing/evidence](testing-evidence.md) | [C20 measured results](maintenance/c20-reproducible-checks.md), [governance checker](../tests/Governance.Checks/README.md), CI artifacts and platform upgrade acceptance |
| Architecture and temporal behaviour | [Architecture](architecture.md), [temporal design](temporal-design.md) | [C11 closure evidence](maintenance/c11-manual-closure.md), [C12 read-only policy](maintenance/c12-ended-plant-policy.md), [C13 transaction evidence](maintenance/c13-structural-transactions.md), [C14 history order](maintenance/c14-history-ordering.md); current source limits are explicit |
| Windows layout and migration contract | [Windows upgrade contract](windows-upgrade-contract.md) | [C10 reconciliation evidence](maintenance/c10-migration-reconciliation.md), Windows Word guides listed in the index |
| Windows backup source, archive compatibility, retention and interrupted restore recovery | [Windows backup format](windows-backup-format.md) | [C06/C07 evidence](maintenance/c06-c07-backup-source-and-format.md), [C08 evidence](maintenance/c08-restore-recovery.md), [C09 evidence](maintenance/c09-backup-retention.md), Windows 04/05 user guides |
| Linux installation and upgrades | [Linux installation](user-guides/linux/installation-upgrade.md) | [Full pre-upgrade backup](user-guides/linux/installation-upgrade.md#2-back-up-and-verify-recovery) |
| Exact Pi 1 v1.3.0 operational ledger adoption | [Linux adoption procedure](user-guides/linux/installation-upgrade.md#historical-pi-1-v130-ledger-adoption) | [Implementation and validation limits](maintenance/pi130-operational-adoption.md); fixture-only historical evidence remains separate |
| Linux routine paired backup and restore | [Runbook](user-guides/linux/OrchidApp-MariaDB-Backup-and-Restore-Runbook.md) | [C17 evidence](maintenance/c17-linux-paired-backup.md); distinguish data restore from whole-machine recovery |
| Shared plant workflows | Windows 03 and Linux 02 Word guides | Maintain shared wording together; platform launch/support details differ |
| Plant-event field error display and regression evidence | [Validation messages](maintenance/event-validation-messages.md) | Existing temporal rules remain in temporal-design.md; platform deployment actions remain in the upgrade checklist |
| Browser client setup | [iOS](user-guides/ios/home-screen-web-app.md), [macOS](user-guides/macos/safari-web-app.md) | These are clients, not server installations |
| Owner's bespoke monitoring | [Local monitoring](local-installation/greenhouse-monitoring.md) | [Current implementation scope](environment-summary-platform.md) |
| Completed C01–C20 implementation evidence | [Archived code backlog](history/code-change-backlog.md) | Stable historical IDs; current state owns new work and remaining acceptance |
| Release history and retired documents | [Release notes](../RELEASE_NOTES.md), [history](history/index.md) | Recent delivery stages remain identifiable |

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

## Photo policy ownership

[Photo handling and recovery](photo-handling.md) owns C15/C19 metadata, orientation, readiness and recovery-record procedures. [C15/C19 evidence](maintenance/c15-c19-photo-handling.md) and [mobile photo evidence](maintenance/win-photo-02.md) record measured checks. Windows/Linux guides link here; the upgrade checklist owns adoption actions.

## Installer backup ownership

[Windows installer backup and recovery](windows-installer-recovery.md) owns C18 mandatory snapshot, archive format, stopped-writer checks, read-only review/extraction and artifact signing evidence. [C18 evidence](maintenance/c18-installer-upgrades.md) records actual fixture scope; the upgrade checklist retains separate Windows/Linux release actions.
