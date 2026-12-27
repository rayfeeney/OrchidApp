# Documentation history

These files preserve previous releases, recent delivery stages and completed reviews. They are not current operating instructions. Start with the [current documentation index](../index.md).

- [Completed C01–C20 code backlog](code-change-backlog.md): closed 1 November 2026; original requirements and evidence retained. Current release and outstanding work are in [current state](../current-state.md).

- [Recent greenhouse change sequence](greenhouse-changes/index.md): records created in the days before this cleanup; intermediate policies have since been superseded.
- [v1.2.0 release snapshot](releases/v1.2.0/release-page.md): preserved release documents and PDFs.
- [Documentation review register](documentation-review/review-register.md): four review rounds and their source-inspection limits. References to original paths inside those reports describe the reviewed snapshot, not current file locations.

- [Pre-reconciliation status record](status-before-v1.5.0-reconciliation.md): earlier v1.4.0 work list, operational and maintenance evidence.
- [Historical Linux delivery changelog](historical-linux-delivery-changelog-2026-10-28.md): former root delivery handover.
- [Unversioned maintenance notes](releases/unversioned-maintenance-notes-before-v1.5.0-reconciliation.md): earlier release-note entries preserved without inventing release attribution.

- [Historical C01-C20 upgrade checklist](upgrade-checklist-c01-c20-before-v1.5.0-reconciliation.md): earlier deployment actions and dated operational/release evidence; superseded by the current checklist.

When retiring a current document, move it here, preserve its date/version/context, identify the replacement and update incoming current links. Preserve original evidence and delivery hashes; do not regenerate them to match later edits.

## Earlier documentation and deployment records

- [October documentation handover](documentation-handover.md) and [original validation record](documentation-validation.json): dated ZIP-based delivery, not a current integration procedure; its referenced change manifest is not available in the repository.
- [Pi 1 live baseline, 7 November 2026](live-pi-baseline-2026-11-07.md): read-only observations, not current machine state.
- [Pi 1 v1.4.0 upgrade record](pi1-v1.4.0-upgrade-runbook.md): superseded deployment instructions; use the current [Linux guide](../user-guides/linux/installation-upgrade.md).
- [Pi 2 standby implementation notes, 14 November](pi2-standby-implementation-notes-2026-11-14.md): superseded by the installed record and current standby guide.

## Dated maintenance and acceptance evidence

The following records retain established paths and original delivery evidence. Earlier pending labels describe the measured delivery stage; they are not outstanding actions unless the current state says so. Current owners are in the [documentation map](../documentation-map.md).

- Completed implementation: [C01/C02](../maintenance/c01-c02-schema-baseline.md), [C03](../maintenance/c03-monitoring-isolation.md), [C04](../maintenance/c04-migration-runners.md), [C05](../maintenance/c05-ci-database-acceptance.md), [C06/C07](../maintenance/c06-c07-backup-source-and-format.md), [C08](../maintenance/c08-restore-recovery.md), [C09](../maintenance/c09-backup-retention.md), [C10](../maintenance/c10-migration-reconciliation.md), [C11](../maintenance/c11-manual-closure.md), [C12](../maintenance/c12-ended-plant-policy.md), [C13](../maintenance/c13-structural-transactions.md), [C14](../maintenance/c14-history-ordering.md), [C15/C19](../maintenance/c15-c19-photo-handling.md), [C16](../maintenance/c16-developer-setup.md), [C17](../maintenance/c17-linux-paired-backup.md), [C18](../maintenance/c18-installer-upgrades.md), [C20](../maintenance/c20-reproducible-checks.md).
- Subsequent source maintenance: [dotenv workflow](../maintenance/development-dotenv-workflow.md), [greenhouse CI modes](../maintenance/ci-greenhouse-modes.md), [event validation messages](../maintenance/event-validation-messages.md), [MySqlConnector update](../maintenance/mysqlconnector-security.md), [earlier physical photo deletion](../maintenance/plant-photo-deletion.md), [mobile photo checks](../maintenance/win-photo-02.md). Current gallery removal retains records/files; the earlier physical-deletion design is not the current policy.
- Historical Linux development: [ledger compatibility](../maintenance/historical-ledger-compatibility.md), [fixture review](../maintenance/historical-linux-fixture-review.md), [adoption](../maintenance/historical-linux-adoption.md), [package/application/recovery](../maintenance/historical-linux-application-recovery.md), [exact Pi 1 adoption](../maintenance/pi130-operational-adoption.md).
- Owner-run Pi operational evidence: [Block 1](../maintenance/pi1-nightly-backup-block1.md), [lock repair](../maintenance/pi1-nightly-lock-recovery.md), [Block 2 and takeover rehearsal](../maintenance/pi2-standby-preparation.md). These are dated records, not an assertion of current health.
- Completed [MariaDB 11.8 programme](../testing/automated-testing-mariadb118-plan.md), [Activity 14 release acceptance](../testing/activity-14-release-acceptance.md) and [earlier release notes](releases/release-notes-before-documentation-cleanup.md).
