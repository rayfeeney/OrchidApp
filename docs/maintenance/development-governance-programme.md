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
| 04 | Implement approved procedures/standards, programme record, documentation ownership and PR template; validate scope, links, content and contribution; obtain owner acceptance and merge/housekeeping. | Owner accepted and closed |
| 05 | Implement and baseline approved automated checks; validate and configure approved GitHub controls. | In progress |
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
## Activity 04 closure evidence

Owner accepted the six-file implementation (head 935735092566438e07b5f63f47a2d9fae1f1572d; 326 insertions, 3 deletions). All eight PR CI checks passed. Owner acceptance and squash-merge authorisation are recorded in [PR #418](https://github.com/rayfeeney/OrchidApp/pull/418#issuecomment-8118425816). Merged revision 2ed94455cf7f5e03d8947ff244d1209e7ad85ad3; [post-merge CI](https://github.com/rayfeeney/OrchidApp/actions/runs/52097154167) passed all eight jobs. Owner verified identical tree ca8a47aa5c44d77f8347ab43c57f73112106d56b, fast-forwarded main, removed the completed local and remote branch, pruned, and confirmed a clean main aligned with origin/main and no additional worktrees. Owner accepted closure and agreed to record it at the start of 05. Node.js 20 action warnings were non-blocking and carried into 05. Independent programme validation remains Activity 07.

## Activity 05 implementation decisions

Baseline: 2ed94455cf7f5e03d8947ff244d1209e7ad85ad3, clean docs/activity-05-governance-controls, single worktree. Classification: significant. Owner authorised 05 and approved the consolidated check approach (reuse existing SDK, Python standard library, Git, PowerShell, Bash and existing CI, with individually justified additional scanner tooling). Scope is the thirteen CHK areas and approved GitHub controls; no application, SQL, operational or general documentation reconciliation changes. No additional expenditure.

| Ref | Owner-approved implementation decision |
| --- | --- |
| DG-05-D01 | Audit direct and transitive NuGet dependencies with existing SDK tooling; use pip-audit for Python test dependencies; use GitHub Dependabot monitoring/security updates without automatic merging. |
| DG-05-D02 | Use pinned, verified standalone Gitleaks CLI and approved GitHub secret scanning/push protection; redact sensitive findings; do not scan untracked private configuration; assess findings individually. |
| DG-05-D03 | Existing compiler/SDK analyzers and non-modifying dotnet format verification; assess and enable eligible free CodeQL default setup with verified initial run. |
| DG-05-D04 | Establish specific owner-approved baselines of actual findings; do not legitimise sensitive content or permit new/worsened violations. |
| DG-05-D05 | Update affected GitHub Actions to compatible Node.js 24 versions without changing existing job names, checks or .NET 8 application policy. |

Owner approved all five decisions. Implementation and acceptance evidence remain to be completed. Tool versions, findings, exception approvals and enforcement must be verified before describing checks/settings as active.

### Activity 05.3 initial structural baseline (candidate, not enforced)

Read-only candidate analysis of the accepted revision verified 14 .NET 8 projects, central version alignment and initial Web lockfile/runtime checks. Of 83 governed Markdown documents, one existing missing target was identified: docs/maintenance/documentation-handover.md references documentation-change-manifest.json (DOC-42, Activity 06). No ownership finding. All 55 Python files and 58 PowerShell files parsed successfully. The agent's Git Bash could not initialise (exit 3221225794); the owner subsequently ran Git Bash -n individually on .githooks/pre-commit, infrastructure/backups/backup_orchids.sh and infrastructure/backups/restore_orchids.sh on the DEV PC, each exit 0. These are syntax checks, not operational tests. Exact Git entries for 255 app/data, 3 app/backups and 1198 app/runtime tracked files were inventoried without opening those files; these are not approved exceptions or proof of sanitisation. Existing findings remain unresolved pending owner decisions. Candidate synthetic tests: 9 passed; existing-history mutation, duplicate timestamp, missing/incorrect contribution evidence, duplicate/worsened baseline finding and changed prohibited blob tested. Compiler and dependency/security analysis, full CI and hosted settings are still pending. Neither application code nor operational data has been changed.

Owner baseline audit using .NET 8.0.428 dotnet list <project> package --vulnerable --include-transitive (Web and Launcher) returned no vulnerable packages for either project using NuGet.org and the configured local Microsoft SDK NuGet source. This covers direct/transitive application dependencies at audit time, not the remaining test dependency, native bundled binaries, or all security weaknesses. Agent JSON query was blocked by DNS/network restriction; owner execution is required for the machine-readable full scan. Candidate dependency parser synthetic tests brought the total to 11 passing tests, including detected advisories and incomplete result refusal.

Owner restored the DevelopmentNative.Checks local test assets with --no-dependencies and ran the same direct/transitive NuGet audit: no vulnerable packages reported; working tree unchanged. Owner created isolated external pip-audit virtual environment, installed version 2.10.1, and audited tests/SharedBrowser.Checks/requirements.txt: no known vulnerabilities found; working tree unchanged. Agent verified pip-audit version and recorded its resolved tool dependency versions. These are actual advisory queries for the stated dependencies, not a comprehensive product security certification.

### CHK-10 initial secret scan (candidate, not accepted)

Owner installed pinned Gitleaks 8.30.1 and verified archive SHA-256 d29144deff3a68aa93ced33dddf84bfdc26070add4aa0f4513094c8332afc4e against upstream manifest and GitHub asset digest. Agent verified scanner version. Initial explicit revision scan reported 2 findings, 50 commits; this was not accepted as complete coverage. Repeated with --full-history --no-ext-diff --no-textconv at the exact accepted commit, upstream default detector rules, no inline allow overrides, redacted logs, metadata-only external report. The repo is not shallow, 423 reachable commits and 386 with numeric text additions; scanner reported 389 commits scanned (~39.93 MB), 7 generic-api-key matches (exit 3). Scanner commit count can differ for commits with no additions; binary payloads and nested archives are not comprehensively examined. No actual detected values were returned or recorded in this document.

Five candidate non-secret dispositions: tests/LinuxAcceptance.Checks/deploy.py line 84 references setup_secret generated at runtime by secrets.token_* (not a hard-coded value); docs/maintenance/pi2-standby-preparation.md line 95 records the report/attempt UUID (standby_acceptance validates UUID, separate random password); .github/workflows/ci.yml lines 41 and 60 identify the same disposable greenhouse CI database fixture configuration; historical SQL backup schemaversion row line 764 contains a 64-hex checksum. Two historical appsettings.Development.json line 10 findings at d5f12980348380d33837139d1fb62b045db803ea and b9778b7fa75987dec7d141ff23c7bea8dc493b25 contain password-bearing local connection strings no longer present as the exact matching lines on the accepted revision. Whether either credential was ever valid is unverified; owner review/rotation if needed remains required. Do not approve blanket secret exclusions or claim no secrets. No repository or GitHub settings changed.

Owner compared the two historical password findings to current development .env locally using the existing literal parser without disclosing values: both different; then confirmed the historical password is no longer used. DG-05-B01 is retired historical credential exposure, not false positive. Merge-aware rerun (--diff-merges=first-parent) scanned 394 commits (423 reachable, 390 with text additions), same seven findings; candidate wrapper with exact approved baseline returned exit 0, zero unapproved findings. Owner approved DG-05-B01 through DG-05-B04: seven exact metadata-only scanner findings (two retired credential exposures, five assessed non-secret patterns), one existing DOC-42 link finding deferred to 06 and 1456 exact existing prohibited-path object identities frozen pending separate review. This does not authorise deletion, rewriting history, modification/reintroduction of existing prohibited content, or deeming it sanitised. The candidate checker tests now pass 14/14. Approval must be reflected in the PR before merge.

Owner executed the quality inventory on the DEV PC: all fourteen projects restored/built in Release (no app/test execution or packaging), each build log independently verified 0 warnings and 0 errors; restore logs showed no warning lines. All four non-modifying dotnet format analyzer/style runs on Web/Launcher generated empty reports. CHK-07 initial compiler/analyzer result: zero findings, exit 0; no quality exceptions required. Working tree remained clean. This does not establish style compliance beyond configured diagnostics or runtime/test results.

The wider static runtime check now detects the previously recorded CODE-01 (two hard-coded 10.11 tool/server guards) and CODE-02 (one 10.11 Windows fallback) as three exact CHK-02 findings. Owner approval required for a specific baseline preserving these separate unresolved implementation defects; no code remediation is authorised under the existing programme scope. No changes to source/application/runtime behaviour have been made.

Owner approved DG-05-B05: retain the three exact existing runtime guard/fallback findings, mapped to CODE-01 and CODE-02, pending separately approved remediation; the checker rejects new/worsened findings. No application changes authorised.

CI candidate: new OrchidApp Governance workflow (structure/evidence, dependency/quality, secret detection); standard eight CI jobs unchanged except first-party action major version updates checkout v5, setup-dotnet v5, setup-python v6, cache v5 and upload-artifact v6 for Node.js 24. Manual historical workflow common actions and pinned QEMU action v4.0.0 upgraded without changing fixture assertions or invocation; the manual historical specimen run is not covered by normal PR CI and must not be claimed as executed. A future run must use its existing explicit controlled fixture contract. No hosted settings changes yet.

Candidate validation: 15 synthetic checker tests passed, including explicit baseline-expansion refusal. Isolated Git review snapshot (not an owner commit) confirmed the scoped 20-path diff, valid approved exception matching, zero unapproved structural/PR findings except agent Git Bash blocked on the same three unchanged scripts already verified by owner on the accepted baseline. Merge-aware Gitleaks review scan reported the same seven exact matches and zero unapproved. The machine-readable dependency wrapper, new hosted workflow, actual GitHub rule settings and manual historical workflow are not yet verified; review, candidate CI, owner acceptance and post-merge evidence are required before closure. No application or operational data files changed. Existing local pre-commit hook remains mandatory.

Activity 05 candidate validation correction V01: first expanded machine-readable dependency audit blocked on a valid .NET 8.0.428 clean JSON response with one expected project and omitted frameworks. Owner supplied the exact successful clean-output shape (exit 0, explicit vulnerability/transitive parameters and advisory sources). Adapt the parser to accept that shape while rejecting malformed, wrong-filter, no-source or reported-problem responses; retain partial results and identify the blocked manifest without exposing scanner output. Regression test verifies this exact case and negative cases. Repeat complete audit before accepting CHK-09; no dependency version or security threshold changed.

Correction V01 validation: all 16 synthetic checker tests passed. The expanded machine-readable dependency audit scanned all three NuGet projects and both Python requirements inventories, including the audit tooling, with zero findings and exit 0 on the DEV PC.

### Activity 05.4-05.6 validation and hosted control evidence (27 December 2026)

Committed head 5f0186409ae5dae1602543ef47d7071982f3a09e: the mandatory pre-commit schema export succeeded without unrelated schema changes; exactly twenty paths committed and the tree was clean. DEV PC structural check exit 0 (1460 existing exact approved findings, zero unapproved); partial CHK-02, CHK-07 and CHK-12 are supplemented by actual runtime, compiler/analyzer and schema CI checks. Committed Gitleaks CHK-10 exit 0, seven approved findings, zero unapproved. [PR #419](https://github.com/rayfeeney/OrchidApp/pull/419) at this head passed all eight existing CI jobs and all three new governance jobs; final corrected-head CI remains required.

Owner configured and independently read back repository settings: squash-only merging, automatic merged-branch deletion, active [Protect main ruleset 30628631](https://github.com/rayfeeney/OrchidApp/rules/30628631) targeting refs/heads/main, no bypass actors, zero required approving reviewers, resolved review conversations, strict up-to-date requirement, deletion/non-fast-forward protection and all eleven named required status checks tied to GitHub Actions application 15368. The default extra approval for unattributed Copilot changes only applies when a nonzero approval count is required. PR #419 remained CLEAN/MERGEABLE after activation. Owner separately enabled and verified dependency graph/vulnerability alerts (successful graph update run 52110074548), Dependabot security updates (enabled and not paused), secret scanning and push protection. No automatic dependency merging was enabled. Additional non-provider patterns and credential validity checks remain disabled under the free-only scope. No paid features were enabled.

Owner enabled CodeQL default setup, default query suite, remote threat model, weekly schedule, standard runner. [Initial run 52110528919](https://github.com/rayfeeney/OrchidApp/actions/runs/52110528919) on main 2ed94455cf7f5e03d8947ff244d1209e7ad85ad3 passed all five analysis jobs. C#, C/C++, and JavaScript/TypeScript each returned zero results; Python returned five high-severity alerts and GitHub Actions eight medium-severity alerts. All five analyses reported no analysis errors or warnings. These are scanner findings, not a certification of security or thirteen confirmed vulnerabilities. CodeQL is additional monitoring, not a twelfth mandatory check.

### Activity 05 correction V02 - initial CodeQL findings

Owner approved DG-05-F01 through DG-05-F04 on 27 December 2026 after read-only inspection of the referenced source.

| Decision | Initial CodeQL alerts | Disposition |
| --- | --- | --- |
| DG-05-F01 | 1-8 (actions/missing-workflow-permissions) | One shared governance omission in .github/workflows/ci.yml. Set workflow-level token permissions to contents: read. Preserve all job names, triggers, action versions, steps, test assertions and required check contexts. Repeat all eleven PR CI checks; verify CodeQL on the corrected main after merge. |
| DG-05-F02 | 9-11 (py/clear-text-storage-sensitive-data) | Reviewed intentional synthetic fixture credentials in container_driver.py, nightly_native_windows.py and standby_checks.py; no operational password identified. Owner accepted these as synthetic-test findings. Preserve isolation, artifact protections and tests. |
| DG-05-F03 | 12 (py/clear-text-storage-sensitive-data) | Valid standby SMTP credential-storage finding. Existing setup uses hidden input, root-only execution, restrictive file creation, separation from backup state and ownership/mode validation. Actual operational permissions and alternative storage need separate authorised review. Keep alert open and track follow-up; do not change live services or credentials in Activity 05. |
| DG-05-F04 | 13 (py/clear-text-logging-sensitive-data) | Source review shows setup returns only a fixed creation-status value, not the entered password. Owner accepted false-positive assessment. |

No alert dismissal, operational verification or remediation of Python code is claimed. No changes to fixtures, operational backup scripts, dependency versions, application, database, package or release behaviour; no new test scope or baseline expansion. General documentation reconciliation remains Activity 06. Current-state and testing evidence receive only the specific new follow-up and validation scope. The corrected head, all eleven CI results, owner acceptance, post-merge validation and housekeeping remain outstanding.

### Activity 05 correction V03 - CodeQL regular-expression finding

At corrected PR #419 head d342ef354ceb414a62139e8c5fd32c810dbeb5fc, all eleven mandatory CI jobs and all five CodeQL analysis jobs passed. The CodeQL results check [161144667193](https://github.com/rayfeeney/OrchidApp/runs/161144667193) reported one new high-severity inefficient regular expression in scripts/check-governance.py (line 29), and PR merge state was BLOCKED. The CHK-05 failure logged for a superseded revision was not present in the final-head successful structure/evidence check. No threshold change or bypass is authorised.

DG-05-F05 approved by owner on 27 December 2026: remove the ambiguous nested repetition from the Markdown link destination pattern, preserve supported Markdown extraction and add bounded regression tests. The destination alternative now consumes one non-parenthesis non-whitespace character per repetition (or one parenthesised segment), rather than a repeatable run of the same characters. Preliminary read-only in-memory comparison over all 84 governed Markdown documents at d342ef354ceb414a62139e8c5fd32c810dbeb5fc found identical extracted link/line pairs (818), with valid image, nested-label, title, space and parenthesised destinations preserved. The candidate completed a 10,000-character malformed destination probe in approximately 0.0033 seconds on the DEV PC; this is not comprehensive performance certification. Add a ten-second isolated subprocess regression for long malformed and valid destinations, and a supported-form compatibility test. Retain existing tests and all exact baselines.

No application, operational, dependency or workflow changes in V03. Isolated candidate copy passed all 18 synthetic checker tests (including the two V03 regressions); patch applicability and whitespace check passed. Committed validation, all eleven final-head CI checks, CodeQL results, owner acceptance and post-merge verification remain required. Keep the existing DG-05-F03 review open; no alert dismissal or scanner severity change is authorised.
