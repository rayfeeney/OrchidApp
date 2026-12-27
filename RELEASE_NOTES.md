# Release notes

## OrchidApp v1.5.0 — MariaDB 11.8

Windows bundles MariaDB 11.8.9. The installer captures an offline recovery
snapshot before upgrading an existing database. Close OrchidApp, keep a
verified backup off the computer, and retain the recovery snapshot until
you have checked your records and photographs. Follow the [Windows
recovery instructions](docs/windows-installer-recovery.md).

On Linux the database server is managed separately. Stop writers and
verify a paired backup before changing the engine or applying migrations.
The exact historical Pi 1 specimen required ledger adoption on MariaDB
10.11 before the engine upgrade. Review the
[Linux installation and upgrade guide](docs/user-guides/linux/installation-upgrade.md)
and the [v1.5.0 upgrade checklist](docs/upgrade-checklist.md#v150-mariadb-118-release-checklist)
before planning an upgrade.

Gate 3 and publication were approved on 29 November 2026. The [release acceptance record](docs/testing/activity-14-release-acceptance.md) identifies the exact source and package hashes, the unsigned Windows installer, clean and historical upgrade/recovery checks, and native versus emulated Linux acceptance. Earlier Windows paths, native historical Linux migration and operational standby/provider acceptance are not certified by that record.

## Historical maintenance and earlier releases

The previously unversioned maintenance entries are retained in [historical maintenance notes](docs/history/releases/unversioned-maintenance-notes-before-v1.5.0-reconciliation.md). They describe source/delivery-stage changes and contemporaneous evidence, not a newly verified allocation to particular releases.

## v1.3.0 source snapshot and documentation correction

The supplied source declares public version 1.3.0 in Directory.Build.props. A verified public release date/change manifest was not supplied; this entry does not invent a release date or certify an existing installer. The source includes name search, formatted genus/taxon notes, client manifest/icons and recent bespoke greenhouse changes. The latter apply only to the owner's installation; explicit installation isolation remains pending code work.

This documentation correction clarifies schema-only new-database creation, later-migration scope, developer prerequisites, current recovery limits and document ownership. It adds the [open code backlog](docs/history/code-change-backlog.md), [maintenance rules](AGENTS.md), corrected platform guidance and [history](docs/history/index.md). No application/script/SQL/CI fixes or new release binaries are included. Runtime/setup/restore/device validation remains necessary.

## v1.2.0 Windows installer model 2026-05-24

Windows distribution moved to the installer model, separating replaceable application files (normally Program Files) from ProgramData user data. The launcher handles legacy discovery/copy and database startup; installer uninstall preserves ProgramData. Keep a verified recovery copy before upgrading. Current source-aware backup, partial migration and settings-restore limitations are in the [Windows contract](docs/windows-upgrade-contract.md) and backlog; earlier safety assertions must not be read as universal guarantees.

The fixed [v1.2.0 publication snapshot](docs/history/releases/v1.2.0/release-page.md) remains historical. The [previous combined release notes](docs/history/releases/release-notes-before-documentation-cleanup.md) preserve original wording and nesting, including v1.2.0 material formerly filed under v1.1.0.

## v1.1.0 Windows support 2026-05-16

The historical Windows ZIP release introduced local backup/cloud-folder workflows and platform guidance. Its ZIP deployment instructions are superseded for public Windows upgrades by the installer model. Do not copy a new ZIP over an installed app.

## v1.0.0 original availability record

The original release described the collection/lifecycle model, MariaDB schema export, web app, photos and Linux hosting. The historical record is preserved above. Current temporal, migration, image-metadata and recovery limits are described by the current contracts; the old guarantees are not evidence those limits were tested or fixed.
