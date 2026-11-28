# Activity 12 database migration and application upgrades

The 28 November 2026 checks used the frozen candidate
`72bc337fc8df682e846e82624e3c02f3fd852d78` from
[PR #407](https://github.com/rayfeeney/OrchidApp/pull/407).
The [Activity 11 repeat](activity-11-repeat.md) records the separate clean
installation, deployment and backup round-trip checks.

## Windows

Windows 11 build 26100 x64 ran the published OrchidApp v1.4.0 installer
with MariaDB 10.11.16, then the unsigned candidate installer with MariaDB
11.8.9. The approved v1.4.0 specimen was restored before upgrade.
The historical test startup used a test-only archive module overlay.
The candidate installer captured an offline recovery snapshot and ran
`mariadb-upgrade`. All 20 existing media files matched by hash. Launcher
readiness, Chromium plant and JPEG/HEIC operations, backup, restart,
reopen, round-trip integrity and uninstall preservation passed.

A second clean Windows Sandbox restored the offline snapshot. All 3,848
files matched its manifest. The v1.4.0 application opened with MariaDB
10.11.16, returned readiness and the Plants page, and reported four
plants, the expected baseline ledger and 20 restored media files.

| Windows input | SHA-256 |
| --- | --- |
| Published v1.4.0 installer | `b271d9b1da0c351b28736a660c2952c10e14acb3c716da0e048c57d83d26b318` |
| Approved v1.4.0 specimen | `18a10fb72501cf412c3bc8a599dbc693069497665b59c00945f3740a11375786` |
| Unsigned candidate installer | `cfea7e721d239a10f4d16246163da9f81748d9bd4342cfa485146f0bd4876fa5` |
| Offline recovery snapshot | `50fd873fd82253b8a33d46624edadf9d0638d3b44060cf83b447fcc291b25547` |

## Linux

The approved [historical Linux specimen](../historical-linux-upgrade.md)
had SHA-256 `7ffd16949ae07238f31447ad7d64e1444e898a00248b8e14757533bcbf00f3b5`.
An isolated Docker test upgraded a copy of the MariaDB 10.11.14 data
directory to 11.8.9. The engine upgrade completed and all 24 application
tables passed the upgrade check. The row fingerprint also matched after
restarting the preserved 10.11.14 copy.

Adoption after the engine upgrade was refused by the exact-schema check.
The engine reported different metadata for three view columns. A fresh
copy passed the unchanged adoption check on 10.11.14 and preserved all
245 historical ledger entries. The adopted copy then upgraded to 11.8.9
and applied the four canonical forward migrations. A repeat found zero
pending. The archived and active ledgers, application row counts and
row-only fingerprints matched expectations. The temporary test wrapper
checked the three observed view metadata differences explicitly in the
post-migration comparison.

The self-contained ARM64 candidate package had SHA-256
`c8dadb344d2cbccc6f083fe8863071b96bb8039f96e1a2dade2913a82bf39384`.
It passed readiness, five HTTP page checks, an existing photo byte
comparison and 17 plant action scenarios. The same application passed
the smoke checks after restart and retained the test writes.

A fresh isolated environment created a paired backup of the historical
baseline using the maintained backup tool and private local rclone
encryption. It restored the database into an empty schema and recovered
the matching historical application, uploads and configuration. State
and the original ledger matched before intentional application writes.
The recovered application passed five page checks, returned matching
photo bytes and saved and reopened a fixture record.

## Evidence and acceptance limits

Local DEV evidence is retained under `dist/activity12-windows-evidence/`,
`dist/orchid-a12-d5173daf20/` and `dist/activity12-linux-app/`. The
Linux application report is in
`evidence-adopt-first/20261128T213812Z-a20eae46/` and the Linux rollback
report is in `rollback-evidence/a685eeb17c5d/`, both relative to the Linux
activity directory. Raw snapshots and private logs stay outside Git.

Linux Activity 12 used isolated Docker databases and ARM64 emulation
with direct HTTP checks. The Linux rollback exercise used the historical
engine and the maintained paired restore procedure. Native Pi hardware,
an in-place Debian package upgrade and provider delivery remain outside
this evidence. Gate 2 requires owner approval after Activity 12 review.
