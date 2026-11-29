# Activity 14 OrchidApp v1.5.0 release acceptance

The draft points to `e0a40c956c66767e71aa2eb4fc716db8be93b3c9`. All eight
[post-merge CI jobs](https://github.com/rayfeeney/OrchidApp/actions/runs/46198551916)
passed. The tested package hashes matched the unpublished draft assets.

| Package | SHA-256 |
| --- | --- |
| OrchidAppSetup-1.5.0.exe | `7c8a25b70bfc411499fd4be90bc3b223d00d1b1e170124b507e32983b5730f75` |
| OrchidApp-v1.5.0-RaspberryPi-Linux-arm64.zip | `c13ea6cd17016541016a9e344fd5bdeebac663f47188b696bd3ad6b0edb14299` |

## Windows Sandbox

The unsigned installer passed clean installation on Windows 11 x64.
The launcher restored the approved specimen, and Chromium plant and
photo checks, backup round-trip, restart and uninstall preservation
passed. A separate clean guest restored the retained backup and
reopened the witness plant and photos after restart. Media and
launcher settings matched.

A separate historical run upgraded published v1.4.0 and MariaDB
10.11.16 to v1.5.0 and MariaDB 11.8.9. Only the historical startup
used the archive module overlay. The pre-install snapshot, media
preservation, browser checks, backup, restart and uninstall passed.
An independent offline rollback verified all 3,848 snapshot files
and reopened v1.4.0 with MariaDB 10.11.16, four plants, the expected
migration ledger and 20 specimen media files.

## Linux ARM64

Under ARM64 emulation, the approved historical specimen passed
guarded ledger adoption on MariaDB 10.11.14 before engine upgrade
to 11.8.9. All four forward migrations applied, and a repeat found
zero pending. The archived and active ledgers, record counts and
row fingerprints matched expectations. The exact release application
passed readiness, five page checks, specimen photo byte verification,
17 plant-action checks and restart persistence.

On 29 November 2026, a Raspberry Pi 5 Model B Rev 1.1 booted native
Debian 13 ARM64 from a dedicated SD card with the original standby
SSD physically disconnected. The exact package ran against a new
test database on MariaDB 11.8.6. Readiness, 17 plant-action checks
including photo upload and reopen, four page checks after restart,
and persistence of plant, event and photo counts passed. Two
initial attempts stopped on test-runner errors. The successful
retry used the same release ZIP and a new database.

## Scope and evidence

The native Pi run verified fresh application deployment and restart.
Historical migration on 11.8.9 was exercised under emulation.
The separate Linux paired rollback is recorded in
[Activity 12](activity-12-upgrade.md). The native run used direct
loopback HTTP and fixture data. Provider delivery and an in-place
upgrade of the operational standby are outside this evidence.

The test processes stopped before the original SSD was reconnected.
The standby booted from the SSD, both timers were scheduled, and
the accepted recovery record was readable and matched
`orchidset-20261129T020005Z-d273cb983903498cb242201face199a1`.
No job was started manually.

Local DEV reports are retained under `dist/activity14-windows-evidence/`
and `dist/activity14-linux-evidence/`.
The owner approved Gate 3 and v1.5.0 publication on 29 November 2026.
