# Development governance and documentation programme

## Programme control

The owner accepted Activities 01–03 and authorised Activity 04. This record consolidates the decisions accepted during review; it does not certify implementation or CI. Scope is fixed and changes, additional costs and unrelated application remediation require explicit owner approval. Preserve original evidence and approved decisions. Existing governance, platform safety and testing contracts remain applicable.

Activity 01/02 local audit baseline was branch docs/development-branch-cleanup at d7af74f6d92a8aee39b4b360ec760f91f4e29963, with local main and remote-tracking main at 5e2d54f. During Activity 02 [PR #417](https://github.com/rayfeeney/OrchidApp/pull/417) was verified merged at 22c04e3 and its remote branch deleted. The owner subsequently fetched/pruned, fast-forwarded main, verified identical trees for the squash merge, deleted the completed local branch and created docs/activity-04-development-governance from 22c04e3eee1da5256526e34bded691bf48961d35 (tree 2baf4955ab07295593fd52e9e7752d597998bd60). The working tree was clean at activity start.

## Fixed activities and acceptance gates

| Activity | Scope and acceptance | Status |
| --- | --- | --- |
| 01 | Read-only inventory of existing governance, technical standards, validation and controls. | Owner accepted |
| 02 | Read-only gap assessment and evidence, including GitHub settings limitations. | Owner accepted |
| 03 | Approve governance framework and material decisions; verify existing GitHub settings. | Owner accepted |
| 04 | Implement approved procedures/standards, programme record, documentation ownership and PR template; validate scope, links, content and contribution; obtain owner acceptance and merge/housekeeping. | In progress |
| 05 | Implement and baseline approved automated checks; validate and configure approved GitHub controls. | Not started |
| 06 | Reconcile existing documentation and verify technical/user-guide accuracy. | Not started |
| 07 | Independently validate revised framework, documentation and enforcement. | Not started |
| 08 | Owner acceptance, closure and status reconciliation. | Not started |

No application functionality, unrelated refactoring, paid tooling, live operational changes or unapproved defect remediation. Activities are sequential with owner acceptance before progression. GitHub configuration changes and automated check implementation belong to 05, not 04; general documentation reconciliation belongs to 06.

## Accepted design decisions

| Ref | Approved design | Delivery area |
| --- | --- | --- |
| DG-D01 | One authoritative owner per subject; AGENTS rules, CONTRIBUTING process, ownership map, existing technical contracts, current state, testing and upgrade owners; preserve history and avoid unnecessary new files. | 04, 06 |
| DG-D02 | Minor, standard and significant classification with all mandatory baseline, scope, acceptance, impact, validation and completion requirements retained. | 04 |
| DG-D03 | Eight-stage lifecycle: requirements, pre-review, material design approval, implementation, validation, review/acceptance, merge/verification, closure. | 04 |
| DG-D04 | Traceable criteria, decisions, scope, implementation and actual validation; existing issues/PRs or controlled work packages for significant work; approvals not solely in conversation. | 04 |
| DG-D05 | Reuse architecture, existing conventions and shared components; explicit standards for C#, Razor/web, SQL, PowerShell, Python and Bash; baseline existing violations; no unrelated reformatting. | 04, 05 |
| DG-D06 | Document impact routing and explicit Updated / Reviewed – unaffected / Approved deferral / Superseded dispositions; validate links, commands, versions, defaults, platform scope, workflows and Word guides. | 04, 05, 06 |
| DG-D07 | Applicable regression, safe disposable fixtures, before/after baselines and independent review for significant work; distinguish actual result statuses and validation environments. | 04, 05 |
| DG-D08 | Protect secrets, private data, sanitised specimens, dependencies, logging, recovery and local artifacts; evaluate existing tracked data separately. | 04, 05 |
| DG-D09 | Dedicated objective CI governance checks; baseline specific approved exceptions, fail new/worsened findings; no paid tool or unapproved dependency and no weakened CI. | 05 |
| DG-D10 | Protect main, require PRs and mandatory passing checks, owner acceptance evidence, PR template, no force push/deletion, automatic merged branch deletion; accommodate single owner. | 04, 05 |
| DG-D11 | Separate release and operational deployment approvals; exact artifact identity, tested applicable paths, documentation, recovery evidence and accepted limits. | 04, 06 |
| DG-D12 | Definition of completion includes owner acceptance, merge/CI, documentation reconciliation and housekeeping; govern subsequent standard/check/exception changes. | 04, 05 |
| DG-D10-A | Active Protect main ruleset targeting main, no routine bypass; require PR (zero approving reviewers), resolve conversations, current passing status checks; block deletion and force pushing; keep automatic remote merged branch cleanup. | 05 |
| DG-D10-B | Squash-only merge strategy. | 05 |
| DG-D08-A | Enable applicable free GitHub dependency graph/alerts/security updates, secret scanning/push protection and free additional detection; assess code scanning; no automatic dependency merging. | 05 |

All decisions above were owner-approved; the third configuration approval was recorded under DG-D08-A (called DG-D10-C in the approval message).

## Activity 01 evidence

Existing owners: [AGENTS](../../AGENTS.md), [contributing](../../CONTRIBUTING.md), [documentation map](../documentation-map.md), [architecture](../architecture.md), [database creation](../database-creation.md), [migration runners](../migration-runners.md), [temporal design](../temporal-design.md), [testing inventory](../testing-evidence.md), [upgrade checklist](../upgrade-checklist.md). Existing programme precedent: [MariaDB 11.8 programme](../testing/automated-testing-mariadb118-plan.md) and its accepted gates.

At the audit baseline there were eight standard CI jobs (isolated features, greenhouse integration, lifecycle closure, Linux backup, standby native, Linux ARM64 build, schema contract, Windows package), one manual historical Linux workflow, 20 suite directories and 118 tracked test files. Local core.hooksPath was .githooks; the pre-commit hook exports schema/checksums and aborts on failure. global.json, Directory.Build.targets, Directory.Build.props and the Web NuGet lockfile already provide build controls. Existing tests include disposable database, browser, Windows Sandbox, Debian 12/13 guest, ARM64 emulation and physical Pi acceptance, with different limits. Review was static; no build, hook or application tests executed.

## Activity 02 governance gap register

All findings were accepted for design addressing; do not close them until verified implementation. Priorities are review priorities, not permission to expand scope.

| ID | Finding | Approved decisions |
| --- | --- | --- |
| GAP-01 | No standardised acceptance process across all work. | D02, D03, D04 |
| GAP-02 | Pre-implementation review lacks prescribed evidence. | D03, D04 |
| GAP-03 | Material decisions lack consistent traceable approval. | D04 |
| GAP-04 | Criteria, code, docs and tests insufficiently linked. | D04 |
| GAP-05 | Governance duplication across documents. | D01 |
| GAP-06 | No consistent review of standards themselves. | D12 |
| GAP-07 | Documentation impact not systematically evidenced. | D06 |
| GAP-08 | No internal Markdown link/anchor automation in inspected CI. | D09 |
| GAP-09 | No systematic version, command, config/path consistency checks. | D06, D09 |
| GAP-10 | Ownership map lacks implementation-to-doc routing. | D01, D06 |
| GAP-11 | Current, superseded and historical material mixed. | D01, D06 |
| GAP-12 | Release does not demonstrate documentation currency. | D11 |
| GAP-13 | User-guide workflow/label/screenshot review not evidenced. | D06 |
| GAP-14 | Architecture/reuse review not consistently evidenced. | D05 |
| GAP-15 | No consolidated cross-language conventions. | D05 |
| GAP-16 | No repository-wide formatting/static-analysis policy identified. | D05, D09 |
| GAP-17 | No consistent build-warning baseline policy. | D05, D09 |
| GAP-18 | Dependency/runtime consistency not enforced throughout. | D05, D09 |
| GAP-19 | Acceptance criteria not consistently linked to actual tests. | D04, D07 |
| GAP-20 | Test selection by change type not clear. | D07 |
| GAP-21 | CI may pass despite governance/docs defects. | D09 |
| GAP-22 | Programme/release acceptance not reconciled with current status. | D11, D12 |
| GAP-23 | No recurring dependency security stage in inspected workflows. | D08, D09 |
| GAP-24 | No general repository-configured secret scan identified; hosted settings initially unverified. | D08, D09 |
| GAP-25 | 258 tracked data/backup files require classification; confidentiality not established. | D08 |
| GAP-26 | No GitHub rulesets. | D10-A |
| GAP-27 | No standard PR template. | D10 |
| GAP-28 | Hosted merge controls initially unverified; authenticated check confirms no branch protection. | D10-A, D10-B |
| GAP-29 | Local completion/cleanup not enforced; reconciled baseline for Activity 04. | D12 |

Decision references Dnn in this register mean DG-Dnn.

### Authenticated GitHub verification (Activity 03)

Owner supplied read-only gh API output: default branch main; automatic merged-branch deletion true; merge, rebase and squash all enabled; classic branch protection response "Branch not protected" (404); rulesets empty. Dependabot security updates, secret scanning, non-provider patterns, push protection and validity checks reported disabled. Dependency graph and alert status still require verification during 05. Do not claim they are active. Ruleset must select actual eight existing check contexts and new governance checks only after those are implemented and validated. No GitHub setting changed in Activities 01–03.

## Activity 05 approved automated-check scope

| Ref | Required check area |
| --- | --- |
| CHK-01 | .NET framework/SDK consistency and existing enforcement |
| CHK-02 | Supported runtime/dependency consistency |
| CHK-03 | Internal Markdown links/anchors |
| CHK-04 | Document ownership references |
| CHK-05 | Change-to-document impact dispositions |
| CHK-06 | Release version consistency |
| CHK-07 | Code quality, proportionate static analysis |
| CHK-08 | PowerShell/Python/Bash syntax |
| CHK-09 | Resolved dependency vulnerabilities |
| CHK-10 | Secret detection |
| CHK-11 | Prohibited paths, data and temporary artifacts |
| CHK-12 | Existing migration/schema/checksum enforcement |
| CHK-13 | Change quality and contribution evidence |

Do not weaken existing CI. Baseline actual findings, record specific approved exceptions and block new/worsened violations; retain meaningful assertions. Assess tooling/license/dependencies and cost before introducing tools. Automated checks cannot prove semantic documentation accuracy or architectural judgment.

## Original documentation audit register (Activity 06 input)

The earlier static audit identified 45 findings; these include confirmed discrepancies and review requirements, not 45 independent implementation defects. The seven Word guides were text-extracted but not visually checked. Reverify findings against the Activity 06 baseline; retain historical references where applicable.

| ID | Affected owner / finding |
| --- | --- |
| DOC-01, DOC-02 | Developer setup still specifies 10.11 paths/prerequisites while packaging specifies 11.8.9. |
| DOC-03, DOC-04 | Database creation lists old baseline 202606041820 (manifest 202610271200) and 10.11 prerequisites. |
| DOC-05, DOC-06 | Linux installation prerequisites 10.11 and inconsistent release-tag/latest origin/main instructions. |
| DOC-07 | Linux paired backup runbook 10.11 prerequisites. |
| DOC-08, DOC-09 | Windows upgrade contract current v1.3.0; engine recovery called candidate. |
| DOC-10 | Upgrade checklist mixes old tasks and current instructions. |
| DOC-11–14 | Current state v1.4.0 title, missing v1.5.0 acceptance, superseded pending requirements and mixed incident/evidence/status. |
| DOC-15–17 | README stale creation blockers, monitoring isolation and v1.4.0 scope. |
| DOC-18–20 | Changelog is historical delivery instructions; release notes mix undated historical pending entries and release attribution. |
| DOC-21 | Completed MariaDB programme not reconciled with current state. |
| DOC-22–24 | Architecture and temporal design stale version/CI description. |
| DOC-25–26 | Contribution and migration-runner test instructions have outdated CI/10.11 prerequisites. |
| DOC-27–28 | AGENTS Linux source selection ambiguity and mixing permanent governance with historical programme conditions. |
| DOC-29–31 | Test inventory stale greenhouse CI version, mixed history and incomplete current testing overview. |
| DOC-32–33 | Windows Sandbox and Linux Acceptance README current vs candidate/baseline distinction. |
| DOC-34 | Windows backup test runtime 10.11 vs current runtime. |
| DOC-35 | Inconsistent test environment/acceptance distinctions. |
| DOC-36–38 | Index prioritises bespoke guides, puts current photo/installer guides under History, points to v1.4.0 current work. |
| DOC-39–40 | Map inconsistent Block 2 status and incomplete post-v1.5.0 ownership/acceptance relationships. |
| DOC-41–42 | Historical documentation handover outside history; missing documentation-change-manifest.json relative link. |
| DOC-43 | Unreferenced Linux full backup pointer. |
| DOC-44–45 | Historical maintenance records mixed with current instructions and overlapping requirements/evidence. |

Word guide reviews: Windows 01 engine upgrade/recovery and accepted limits; Windows 02 launcher/screenshots; Windows 03 and Linux 02 individual photo removal; Windows 04 cloud backup scope; Windows 05 separate-system recovery and compatibility; Linux 01 operator-created database vs first use. Preserve shared platform wording and useful embedded screenshots, render/inspect changed pages.

Separate code defects: CODE-01 scripts/DevSetup/setup.ps1 rejects non-10.11 database server/client; CODE-02 database/scripts/Schema-Baseline.ps1 Windows fallback is MariaDB 10.11. These are not authorised application changes in this programme. Seek separate approval if needed. GAP-25 counts are path inventory only (255 app/data, 3 app/backups), not evidence of secrets; classification/resolution requires care and separate approval for deletion/history rewriting.

## Activity 04 acceptance

Classification: significant controlled governance programme (no application behaviour change). Pre-implementation review used the Activity 01 inventory, Activity 02 gaps, Activity 03 decisions, existing contribution and governance rules, documentation map/index, issue template, CI/hook configuration and completed MariaDB work programme. Reuse the existing authorities and PR/issue workflow; no new tool, framework, runtime, dependency, database, packaging or platform deployment changes. The programme record and PR template are necessary new files; neither is a new technical contract.

| Authority or artifact | Activity 04 impact disposition |
| --- | --- |
| AGENTS.md | Update binding governance requirements and refer to the contribution procedure. |
| CONTRIBUTING.md | Update lifecycle/standards, validation selection, documentation dispositions, security and release requirements. |
| docs/documentation-map.md and docs/index.md | Update ownership and change-impact routing; index the new programme record. |
| .github/pull_request_template.md | New contribution evidence template. |
| This record | New accepted scope, decisions, findings and activity gates. |
| docs/current-state.md, technical owners, testing inventory, existing operating/user guides and release documentation | General reconciliation is scheduled for Activity 06 by the owner's agreed scope. No application behaviour changes or release are authorised in 04. Review future impacts against the then-current implementation. |
| Workflow, hooks, build and packaging configuration | No changes in 04: implementation of new technical controls is explicitly reserved for Activity 05. Existing controls remain required. |

Preserve existing platform and testing contracts. Do not implement new CI checks, modify GitHub settings, change application/SQL/scripts or undertake general documentation reconciliation.

Required completion evidence: exact scoped diff and baseline, link/reference review, cross-check against approved design and requirements, PR evidence and owner approval, applicable local hook and CI results, merged revision and post-merge/housekeeping verification. Do not mark complete before these are observed. Existing repository hook remains required even for docs-only commits; do not bypass it.
