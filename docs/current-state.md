# Current state

Last reconciled: 27 December 2026. This is the current status and outstanding work register, not an operating procedure or proof of live system health.

## Accepted release and completed work

- Current release: OrchidApp v1.5.0 (.NET 8, MariaDB 11.8 target; Windows bundles 11.8.9). Gate 2 approved 28 November and Gate 3/publication approved 29 November 2026. Release source: `e0a40c956c66767e71aa2eb4fc716db8be93b3c9`. See [release notes](../RELEASE_NOTES.md) and [exact package identities and acceptance](testing/activity-14-release-acceptance.md).
- C01-C20 source changes complete; see the [closed code backlog](history/code-change-backlog.md). The fixed [14-activity MariaDB 11.8 programme](testing/automated-testing-mariadb118-plan.md) and its gates are complete.
- Windows Sandbox: clean install, independent restoration, historical v1.4.0/10.11.16 upgrade to v1.5.0/11.8.9 and independent offline rollback passed within the documented scope. The installer was unsigned; the historical startup used a test-only archive overlay.
- Linux: historical adoption/upgrade on 10.11.14 to 11.8.9 under ARM64 emulation passed; native isolated Debian 13 ARM64 Pi acceptance used a new test database on 11.8.6. Neither is evidence of a native historical upgrade or operational standby upgrade/provider delivery.
- Prior Pi operational records, recovery, monitoring and maintenance results are retained in the [historical status record](history/status-before-v1.5.0-reconciliation.md). This reconciliation did not inspect live installations or run operational services.
- Development governance Activities 01-06 accepted and closed; Activity 07 local validation and approved correction complete, final PR, owner acceptance and closure pending. See [programme and approved decisions](maintenance/development-governance-programme.md).

## Outstanding work and accepted limitations

| Reference | Status |
| --- | --- |
| Activity 07-08 | Activity 07 local validation and DG-07-F01 correction complete; final committed/hosted checks, independent owner review, acceptance and closure pending. Activity 08 programme acceptance and status reconciliation remain outstanding. |
| CODE-01 / CODE-02 | Existing hard-coded 10.11 setup guards and Windows tool fallback remain unresolved; remediation needs separate owner approval. |
| DG-05-F03 | [Issue #420](https://github.com/rayfeeney/OrchidApp/issues/420): operational credential-storage review; no live changes authorised. |
| DG-05-B01-B05 | Existing exact governance baselines remain subject to their approved dispositions. DOC-42 resolved and its sole CHK-03 exception removed in merged [PR #421](https://github.com/rayfeeney/OrchidApp/pull/421). No expansion authorised. |
| Manual historical Linux workflow | Activity 05 action-version update was not exercised by a manual historical run. Its existing fixture contract and scope still apply. |
| CHAT-R08 / CHAT-R09 | Optional future capture free-space and build/source identity tooling deferred; the frozen historical binary source remains unproven. |
| CHAT-D01 | Four absent photo references on inactive historical specimen records accepted as known data; no live repair instruction. |

Use the [upgrade checklist](upgrade-checklist.md) for a new upgrade and [testing evidence](testing-evidence.md) for verification scope. Preserve exact release identities, signing status and actual per-machine results; do not treat earlier evidence as proof of ongoing operations.
