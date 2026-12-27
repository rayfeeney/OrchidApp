# OrchidApp documentation

Start with the task relevant to you. The accepted release is v1.5.0; see [current state](current-state.md), [release notes](../RELEASE_NOTES.md) and [exact release acceptance](testing/activity-14-release-acceptance.md) for the verified scope and outstanding work. Previous evidence does not certify a new installation or live system.

## Install and protect data

For each release or installed-machine upgrade, use the [Windows and Linux release and upgrade checklist](upgrade-checklist.md). Follow the appropriate detailed procedure and verify recovery before changing durable data.

| Task | Guide |
| --- | --- |
| Install or upgrade a general Raspberry Pi/Linux deployment | [Linux installation](user-guides/linux/installation-upgrade.md) |
| Capture a complete pre-upgrade Linux recovery archive | [Back up and verify recovery](user-guides/linux/installation-upgrade.md#2-back-up-and-verify-recovery) |
| Roll back a Linux installation | [Recover a pre-upgrade archive](user-guides/linux/installation-upgrade.md#recover-a-pre-upgrade-archive) |
| Routine Linux paired data backup and isolated restore | [MariaDB runbook](user-guides/linux/OrchidApp-MariaDB-Backup-and-Restore-Runbook.md) |
| Windows installation or upgrade | [Windows 01](user-guides/windows/01-InstallOrUpgradeOrchidAppOnWindows.docx) |
| Windows first use | [Windows 02](user-guides/windows/02-PrepareOrchidAppForFirstUse.docx) |
| Windows plant management | [Windows 03](user-guides/windows/03-AddAndManagePlantsInOrchidApp.docx) |
| Windows cloud backup | [Windows 04](user-guides/windows/04-ConfigureCloudBackupFolderInOrchidAppForWindows.docx) |
| Windows recovery | [Windows 05](user-guides/windows/05-RecoverOrchidAppOnReplacementWindowsComputer.docx) |
| Linux first use | [Linux 01](user-guides/linux/01-PrepareOrchidAppForFirstUseLinuxPi.docx) |
| Linux plant management | [Linux 02](user-guides/linux/02-AddAndManagePlantsInOrchidApp-LinuxPi.docx) |
| iPhone/iPad Home Screen client | [iOS client](user-guides/ios/home-screen-web-app.md) |
| Mac Safari Dock client | [Mac client](user-guides/macos/safari-web-app.md) |

The seven Word guides are current editable originals; earlier screenshots illustrate workflows, not current-release device acceptance.

## Develop and maintain

- [Mandatory repository rules](../AGENTS.md), [contribution process and standards](../CONTRIBUTING.md), and [development governance programme](maintenance/development-governance-programme.md).
- [Documentation ownership and maintenance](documentation-map.md) identifies authoritative subjects and required review routing.
- [Developer machine and first run](development-setup.md).
- [Testing inventory, evidence and acceptance scope](testing-evidence.md).
- [Architecture](architecture.md), [temporal design](temporal-design.md), [schema-only creation](database-creation.md) and [migration runners](migration-runners.md).
- [Historical Linux fixture acceptance contract](historical-linux-upgrade.md) is an isolated, exact historical test path, not general Linux deployment.
- [Windows upgrade contract](windows-upgrade-contract.md), [installer backup and recovery](windows-installer-recovery.md), and [Windows backup format and interrupted restore](windows-backup-format.md).
- [Third-party notices](../THIRD_PARTY_NOTICES.md).

## Application references

- [Formatted genus/taxon notes](rich-notes.md).
- [Return navigation](navigation.md).
- [Botanical and active-plant search](name-search.md).
- [Photo handling, gallery removal, readiness and recovery](photo-handling.md).

## Owner's installation only

[Local greenhouse monitoring](local-installation/greenhouse-monitoring.md) covers bespoke feeds, charts, costs and permissions for one installation. [Monitoring activation](environment-summary-platform.md) explains the default-off platform policy. Other installations do not require these data objects, grants, importers or settings.

- [Pi 1 opt-in nightly multi-database backup and email](user-guides/linux/nightly-multi-database-backup.md).
- [Pi 2 nightly standby restore](user-guides/linux/nightly-standby-restore.md).
- [Pi 2 manual takeover and isolated writable rehearsal](user-guides/linux/pi2-manual-takeover.md).
- [Exact historical Pi 1 ledger adoption](user-guides/linux/installation-upgrade.md#historical-pi-1-v130-ledger-adoption) applies only to the reviewed historical origin.

Earlier installed backup/standby evidence is linked from these guides and the history index; it is not a new operational health check.

## Automated testing and MariaDB 11.8 programme

- [Completed controlled programme, scope and gates](testing/automated-testing-mariadb118-plan.md) and [v1.5.0 acceptance](testing/activity-14-release-acceptance.md). Current testing requirements and actual environment distinctions are in [testing evidence](testing-evidence.md).

## History

[Documentation history](history/index.md) indexes retired instructions, dated maintenance evidence, completed implementation and prior release publications. They are not current operating procedures. Retire superseded guides with replacement pointers and updated incoming links; preserve historical results and scope.
