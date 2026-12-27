# Development governance and documentation programme

## Programme control

This record consolidates approved decisions, implementation and evidenced acceptance for the fixed development governance programme. Activities 01-07 are accepted and closed; the final Activity 08 acceptance and closure are evidenced by the pull request delivering this reconciliation. Earlier stage records retain their original point-in-time scope and pending gates; read subsequent closure evidence for the final disposition. Scope is fixed and changes, additional costs and unrelated application remediation require explicit owner approval. Preserve original evidence and approved decisions. Existing governance, platform safety and testing contracts remain applicable.

Activity 01/02 local audit baseline was branch docs/development-branch-cleanup at d7af74f6d92a8aee39b4b360ec760f91f4e29963, with local main and remote-tracking main at 5e2d54f. During Activity 02 [PR #417](https://github.com/rayfeeney/OrchidApp/pull/417) was verified merged at 22c04e3 and its remote branch deleted. The owner subsequently fetched/pruned, fast-forwarded main, verified identical trees for the squash merge, deleted the completed local branch and created docs/activity-04-development-governance from 22c04e3eee1da5256526e34bded691bf48961d35 (tree 2baf4955ab07295593fd52e9e7752d597998bd60). The working tree was clean at activity start.

## Fixed activities and acceptance gates

| Activity | Scope and acceptance | Status |
| --- | --- | --- |
| 01 | Read-only inventory of existing governance, technical standards, validation and controls. | Owner accepted |
| 02 | Read-only gap assessment and evidence, including GitHub settings limitations. | Owner accepted |
| 03 | Approve governance framework and material decisions; verify existing GitHub settings. | Owner accepted |
| 04 | Implement approved procedures/standards, programme record, documentation ownership and PR template; validate scope, links, content and contribution; obtain owner acceptance and merge/housekeeping. | Owner accepted and closed |
| 05 | Implement and baseline approved automated checks; validate and configure approved GitHub controls. | Owner accepted and closed |
| 06 | Reconcile existing documentation and verify technical/user-guide accuracy. | Owner accepted and closed |
| 07 | Independently validate revised framework, documentation and enforcement. | Owner accepted and closed (PR #422) |
| 08 | Owner acceptance, closure and status reconciliation. | Final reconciliation; acceptance and closure determined by the delivering PR's recorded gates |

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

### Activity 05 closure (27 December 2026)

Owner [accepted Activity 05 and authorised merge](https://github.com/rayfeeney/OrchidApp/pull/419#issuecomment-8123231039). Final head a2a24817559ed8d650ed6bbe6c07329a402e0bdc passed all 18 checker regression tests and 17 hosted checks (11 mandatory, five CodeQL analysis jobs and CodeQL results). Squash-merged as a7e759af9abad3858ab224ff53398a2c637adc46; identical tree 8bf9e8e11b44e24a1ec45042c1cab76cbfc9401c verified. Post-merge [CI](https://github.com/rayfeeney/OrchidApp/actions/runs/52126666877), [Governance](https://github.com/rayfeeney/OrchidApp/actions/runs/52126666867), [CodeQL](https://github.com/rayfeeney/OrchidApp/actions/runs/52126666264) and [Dependency Graph](https://github.com/rayfeeney/OrchidApp/actions/runs/52126674364) all passed. Eight workflow-permission alerts resolved, regex alert absent and five previously assessed Python alerts remain open; operational follow-up [#420](https://github.com/rayfeeney/OrchidApp/issues/420). No alert dismissals or bypass. Remote and local feature branches removed; one worktree, clean main aligned with origin/main. [Closure evidence](https://github.com/rayfeeney/OrchidApp/pull/419#issuecomment-8123428275).

## Activity 06 - Documentation reconciliation

Owner authorised Activity 06 and created docs/activity-06-documentation-reconciliation from clean main and origin/main at a7e759af9abad3858ab224ff53398a2c637adc46. Owner approved DG-06-D01 through DG-06-D07 on 27 December 2026: concise current state and retained historical evidence; accurate technical documentation without unapproved code remediation or conflating fixture requirements; verified release attribution only; one authoritative owner per subject and historical separation; resolve DOC-42 and remove only its precise approved structural exception; review all seven current Word guides including visual/workflow consistency; controlled stages on one activity branch with final PR, owner acceptance, CI and housekeeping.

Scope: reconcile DOC-01 through DOC-45 and the seven current Word guides. No application/operational remediation, live system checks, changes to accepted test fixtures or expansion of approved baselines. Sequence: 06.1 baseline/closure; 06.2 reverify findings; 06.3 current-state/release/upgrade records; 06.4 technical/development/operations; 06.5 tests and evidence; 06.6 Word guides; 06.7 navigation/ownership/history; 06.8 validation and acceptance. Stage 06.3A reconciles current status, README, release notes, former root delivery changelog and completed MariaDB programme, preserving historical records. Upgrade checklist reconciliation is the next batch; remaining findings and Word review are not claimed complete.

Stage 06.3A: owner applied the ten-path patch after SHA-256, whitespace and applicability checks; no unrelated paths or diff whitespace errors. Stage 06.3B reconciles DOC-10: replace the mixed historical/action checklist with a reusable per-release and per-machine checklist; preserve the complete earlier C01-C20 checklist in history and retain incoming section-link compatibility. Routine Pi source deployment explicitly uses the latest GitHub main detached; package acceptance, exact historical adoption and matching recovery sets remain distinct. No release or live deployment was performed or authorised by this documentation change. Technical platform details and navigation/ownership labels will be reconciled in the subsequent approved stages.

Stage 06.3B: owner applied the four-path patch with checksum, applicability and whitespace checks passed. Stage 06.4A reconciles DOC-01 through DOC-09 across six technical/platform documents. Source inspection confirms current schema cutoff 202610271200, current CI MariaDB 11.8.9 and Windows package runtime 11.8.9. CODE-01 setup version guards and CODE-02 Windows tool fallback remain exactly as implemented; document the new-checkout blocker and explicit tool selection without bypassing hooks or changing scripts. Preserve the exact historical 10.11 fixture/adoption rules and separate actual v1.5.0 release acceptance from new operational approval. No commands executed against a database or live installation. Stage 06.4B will reconcile architecture, migration and contribution/agent guidance.

Stage 06.4A: owner applied the seven-path patch, with checksum, applicability and whitespace checks passed. Stage 06.4B reconciles DOC-22 through DOC-28 across architecture, temporal design, contribution, migration-runner and agent guidance. Verified version 1.5.0 in Directory.Build.props, 11.8.9 CI schema service and Windows package runtime, lifecycle/browser job, and PhotoPipeline limits (25 MiB/64 million pixels); architecture now points to the authoritative photo and paired-backup contracts instead of superseded limits/mirror assumptions. The closed MariaDB programme remains historical; permanent development and release rules are retained. Historical 10.11 fixtures remain separate from current checks. No code, workflows, fixture requirements or approved exceptions change. Stage 06.5 will reconcile the detailed test inventory and evidence.

Stage 06.4B: owner applied the six-path patch; checksum, applicability and whitespace checks passed. Stage 06.5 reconciles DOC-29 through DOC-35. Read-only inventory at the Activity 06 baseline: 124 tracked files in 21 test directories, eight standard CI jobs, three governance jobs and one manual historical workflow. Testing-evidence now owns current job/suite selection, isolated prerequisites and actual environment distinctions, with dated prior evidence retained separately. Windows Sandbox default remains the pinned v1.4.1 installer; the existing paired explicit SHA/revision arguments select the verified v1.5.0 or approved candidate, without changing specimen or previous-installer pins. Linux Acceptance default remains the Debian 12/10.11.19 baseline and --target the Debian 13/11.8.9 disposable guest. The optional native Windows nightly test specifically requires its fixed MariaDB 10.11 path; preserve the historical fixture and document its limit. No test code, package, fixture or workflow changed; no new test execution or live environment claimed. Stage 06.6 is the controlled review of seven Word guides.

Stage 06.5: owner applied the 6-path patch with checksum, applicability and whitespace checks passed. Stage 06.6 reconciles all seven current Word user guides under DG-06-D06. Original and final candidate documents were exported through Microsoft Word on the DEV PC and all 78 pages in each set visually reviewed. An intermediate cloud backup export had a seventh page containing a redundant closing paragraph; the final six-page rendering resolves it. Final guide page counts: Linux 01/02 nine/seventeen; Windows 01/02/03/04/05 thirteen/nine/seventeen/six/seven. All 90 embedded image instances and all package members other than document.xml are unchanged; the exact candidate SHA-256 identities matched the rendered copies. The Windows installation guide records v1.5.0/11.8.9, verified installer identity, protection and recovery limits, including the historical test-only startup overlay. First-use guidance distinguishes Windows launcher readiness from operator-created Linux schema; cloud and replacement-computer guides distinguish synced/downloaded recovery copies from tested restore. Both plant guides describe the current non-destructive gallery removal, confirmation/cancellation, retained record/files/observation, main-image replacement, ended-plant limits and no gallery restore button. Existing screenshots are illustrative earlier captures; no current-release device screenshots or live workflows were captured or independently re-exercised in this documentation activity. No application, database, test or workflow changes. Stage 06.7 will reconcile navigation, ownership and historical labels.

Stage 06.6: owner applied the eight-path patch; checksum, applicability and whitespace checks passed. Stage 06.7 reconciles DOC-36 through DOC-45. The index now prioritises general user/platform tasks, current contracts and source development; owner-specific Pi procedures are expressly separate. The map distinguishes current owners, completed programmes, evidence and historical scope, with exact full pre-upgrade archive capture and rollback links. The closed October handover and its unchanged validation JSON, dated Pi baseline and v1.4.0 Pi deployment record are relocated to history, with historical context and incoming current links corrected. No tracked change manifest was found in available Git history; retain its name as a historical reference, not an active broken link or fabricated artifact. DOC-42's exact CHK-03 exception is removed under DG-06-D05; all other baseline entries, metadata and 1456 prohibited-object identities remain unchanged. Dated maintenance reports remain at stable paths and are classified in the history index; their measured outcomes are not rewritten. No new live tests, changes to operational procedures, or expansion of scope. Final validation, PR review, acceptance and closure remain Stage 06.8.

Stage 06.7: owner applied the navigation/history and exact exception-retirement patch; checksum, applicability and whitespace checks passed. Stage 06.8 pre-commit reconciliation verified all 45 paths (41 present candidates and four retired source paths) against the approved stage artifacts, including seven exact Word-package hashes. The current governed Markdown snapshot has zero link findings (formerly one DOC-42 finding), all required owners remain referenced, and the non-expanding-baseline guard confirms one exact exception removed and none added. All 18 existing synthetic governance regression tests passed locally. The four original historical documents have replacement paths in history; two pure moves retain the original bytes, the other two preserve content with scope/relative-link corrections. The 1456 frozen prohibited-object identities are unchanged and remain an approved baseline, not a sanitisation claim.

| Original audit scope | Reconciliation evidence |
| --- | --- |
| DOC-01-09 | Stage 06.4A: development, database creation, Linux prerequisites/recovery and Windows runtime/upgrade ownership. CODE-01 and CODE-02 remain explicitly documented existing code limitations, not resolved code defects. |
| DOC-10 | Stage 06.3B: reusable release and per-machine checklist, historical checklist retained. |
| DOC-11-21 | Stage 06.3A: current state, README, release notes, changelog, retained history and closed MariaDB programme. |
| DOC-22-28 | Stage 06.4B: architecture, temporal design, migration runners, CONTRIBUTING and AGENTS rules. |
| DOC-29-35 | Stage 06.5: test inventory, environment distinctions and exact historical fixture requirements. |
| DOC-36-45 | Stage 06.7: current navigation, ownership, dated evidence classification, full Linux backup pointers and the exact DOC-42 exception retirement. |
| Seven Word guides | Stage 06.6: 78 final pages, 90 preserved embedded image instances, current text/source comparison and Word rendering. Earlier screenshots remain illustrative. |

No application, SQL, workflow, operational or test implementation change is intended. The local hook, committed structural check, hosted CI/governance/CodeQL and owner independent review and acceptance must still be evidenced on the final revision. A successful source/document check does not establish live-machine health, new device acceptance or completion of separate issue #420. Closure requires the approved squash merge, post-merge verification and branch/worktree housekeeping.

## Activity 07 - independent validation and correction DG-07-F01

Owner authorised Activity 07 from clean main and origin/main at 20a308981292842657bbb5bc6f366bff3108a9ec and approved DG-07-D01 through DG-07-D07 on 27 December 2026: revalidate all 29 governance gaps, 45 documentation findings and seven Word guides, all 13 automated control areas and actual hosted configuration, exercise ten AI-assisted development scenarios, retain limitations and obtain separate approval for remediation, and record acceptance evidence. Stage 07.6 synthetic dry runs identified DG-07-F01: a standalone change to scripts/run-feature-checks.py did not route to the testing and acceptance-tooling documentation owners, so a complete-shaped PR body with no dispositions was accepted. Owner approved the exact-path routing correction on 27 December 2026, including regression coverage and documentation. The authoritative map remains the source of required paths. No change to application, workflow, operational tests, or exception baseline is authorised. Validate new routing with the actual map and repeat checker tests; final revision, CI and owner acceptance remain pending.


### Activity 06 closure (27 December 2026)

Owner [accepted Activity 06 and authorised merge](https://github.com/rayfeeney/OrchidApp/pull/421#issuecomment-8125640678). Exact head 6995ab18664094d567effc4fc189ebaf70c4c55f: 18 checker regressions and all 17 hosted checks passed; local schema-export hook passed without schema changes; 45 approved paths matched. Squash merge 20a308981292842657bbb5bc6f366bff3108a9ec, identical tree fa92d754320ff6d33513811d78bb8d7d5d94087d. Post-merge [CI](https://github.com/rayfeeney/OrchidApp/actions/runs/52141527098), [Governance](https://github.com/rayfeeney/OrchidApp/actions/runs/52141527042) and [CodeQL](https://github.com/rayfeeney/OrchidApp/actions/runs/52141526419) passed. Clean main aligned, one worktree, remote/local branch removed and references pruned; [closure record](https://github.com/rayfeeney/OrchidApp/pull/421#issuecomment-8125972225). Prior pending statements above describe the delivery stage, not outstanding Activity 06 work.

### Activity 07.1-07.3 baseline and validation

Significant validation/evidence work; the correction is limited to the approved governance checker. Activity 07.1 clean scoped branch confirmed at the exact Activity 06 merge. This is a fresh evidence-based reassessment by the implementation assistant; not a claim of independent third-party review. Owner independent review of diff, evidence, residual limitations and final acceptance remains required. No live collection, operational systems, new release, paid tooling or extra application changes.

Activity 07.2: all 29 gaps assessed against existing repository owners, checker source, exact exception records and Activity 05/06 acceptance. The next table is a baseline assessment (not a new blanket approval). A = automated, P = procedural, O = owner, M = mixed. Mapped means identified control, not universal machine enforcement. R = reconciliation or approved residual. Subsequent stages below record targeted evidence.

| Gap | Decision | Baseline evidence and enforcement boundary | Class | Baseline status | Subsequent checks |
| --- | --- | --- | --- | --- | --- |
| GAP-01 Standardised acceptance | D02/D03/D04 | CONTRIBUTING Classification/Lifecycle and gates defines three classifications, eight gates and mandatory acceptance; PR template fields; CHK-13 checks evidence shape, owner validates substance. | M | Mapped | 07.4/07.6 |
| GAP-02 Pre-implementation evidence | D03/D04 | AGENTS Pre-implementation review, CONTRIBUTING lifecycle stage 2, PR template pre-implementation section; actual architectural/technical review is human. | M | Mapped | 07.6 |
| GAP-03 Traceable approval | D04 | CONTRIBUTING lifecycle stage 3 and contribution evidence; material decision IDs and owner approval before implementation; PR #419/#421 acceptance recorded. CI cannot authenticate approval semantics. | M | Mapped | 07.6 |
| GAP-04 Criteria/code/docs/tests traceability | D04 | CONTRIBUTING lifecycle stages 1/5/6 and PR template; CHK-05/13 require dispositions/fields; traceability adequacy and actual results are reviewed by owner. | M | Mapped | 07.4/07.6 |
| GAP-05 Duplication of governance | D01 | docs/documentation-map.md assigns rules to AGENTS, process/standards to CONTRIBUTING, programme to programme record; docs/index.md points to owners. CHK-04 verifies listed owners, not semantic duplication. | M | Mapped | 07.3 |
| GAP-06 Review standards | D12 | CONTRIBUTING Definition of completion and ongoing governance requires controlled changes to standards/tooling/thresholds, applicability review and recurring-failure review. No mandatory automated cadence claimed. | P | Mapped | 07.6 |
| GAP-07 Documentation impact | D06 | CONTRIBUTING four precise dispositions; documentation-map routing; PR template; CHK-05 verifies routes and actual updated paths, human checks reasons. | M | Mapped | 07.3/07.4/07.6 |
| GAP-08 Link automation | D09 | CHK-03 in structural checker/governance workflow; baseline now zero exact approved link findings; PR #421 checks passed. Common Markdown forms only, not external link/Word/general renderer completeness. | A | Mapped | 07.3/07.4 |
| GAP-09 Version/command/config/path consistency | D06/D09 | CHK-01/02/03/06 detect specific version/path/link patterns; CONTRIBUTING requires manual source comparison of commands/config/defaults and platforms; not comprehensive semantic automation. | M | Mapped | 07.3/07.4 |
| GAP-10 Impact routing | D01/D06 | documentation-map.md nine subject routing rows; checker route_subjects and required_dispositions; human review for cross-cutting changes. | M | Mapped | 07.4/07.6 |
| GAP-11 Current and historical separation | D01/D06 | docs/index.md, documentation-map Review and retirement, docs/history/index.md; PR #421 relocated four former paths with preserved history. Scope of governed Markdown excludes fixed historic evidence. | M | Mapped | 07.3 |
| GAP-12 Documentation currency at release | D11 | CONTRIBUTING Release and deployment acceptance, AGENTS Release governance, docs/upgrade-checklist Release preparation and per-upgrade record; accepted v1.5.0 evidence distinct from a new release. Future owner release gate, no new packaging. | O/P | Mapped | 07.3/07.6 |
| GAP-13 User-guide workflow review | D06 | CONTRIBUTING Documentation impact; map Word guides and publication; Activity 06 recorded 7 guides/78 pages/90 image instances and earlier screenshots explicitly illustrative. No new device acceptance. | P | Mapped | 07.3 |
| GAP-14 Architecture/reuse | D05 | AGENTS Architectural consistency/pre-implementation and CONTRIBUTING Technical standards/lifecycle stage 2, PR template. Review rather than machine certification. | P | Mapped | 07.6 |
| GAP-15 Cross-language standards | D05 | CONTRIBUTING Technical standards covers C#, Razor/web, SQL, PowerShell, Python and Bash; unchanged .NET 8 and existing contracts. Not every convention machine-enforced. | M | Mapped | 07.4/07.6 |
| GAP-16 Formatting/static analysis | D05/D09 | CHK-07 whitespace, compiler and warning-severity non-modifying analyzer/style scope; CHK-08 syntax; CodeQL additional monitoring. Explicit limitations for languages/diagnostics outside configured checks. | M | Mapped | 07.4/07.5 |
| GAP-17 Warning baseline | D05/D09 | quality-baseline.json zero exceptions; exact diagnostic accounting in audit-governance-quality.py; Activity 05 builds 14 first-party projects, four analyzer/style reports; workflow repeats. | A | Mapped | 07.4 |
| GAP-18 Runtime/dependency enforcement | D05/D09 | .NET 8 SDK/target/lock/version controls CHK-01/02, CHK-09 plus existing builds/runtime/package tests. Three exact CHK-02 exceptions remain CODE-01/CODE-02, not resolved defects. | M | Mapped | 07.4 |
| GAP-19 Criteria and actual tests | D04/D07 | CONTRIBUTING Lifecycle/Validation selection and evidence; PR template explicit actual/blocked/not-executed results and independent review. CI cannot prove all criteria covered. | M | Mapped | 07.6 |
| GAP-20 Test selection | D07 | CONTRIBUTING Validation selection and evidence, docs/testing-evidence.md Current test inventory and boundaries; separate local/CI/manual/installed/operational contexts. | P | Mapped | 07.3/07.6 |
| GAP-21 Governance CI | D09 | governance.yml three jobs, 13 check areas and context guard; PR #421 17 checks passed and postmerge all three workflows passed. Scope incomplete for semantic truth, owner judgement and unconfigured analyses. | M | Mapped | 07.4/07.5 |
| GAP-22 Current programme/release state | D11/D12 | docs/current-state and programme status owners, release checklist and accepted release evidence; both documents still label 06 in progress and DOC-42 pending although PR #421 closed. Reconcile this known status lag in controlled Activity 07 evidence, then Activity 08 programme closure. | P | R — status update pending | 07.3/07.7 |
| GAP-23 Recurring dependency audit | D08/D09 | governance.yml dependency/quality job installs pinned isolated audit requirements and audits resolved NuGet/Python; prior correct machine-readable audit covered five inventories; native binaries not all audited. Hosted Dependabot to recheck. | M | Mapped | 07.4/07.5 |
| GAP-24 Secret detection | D08/D09 | governance.yml pinned Gitleaks with verified Linux archive; metadata-only history scan; seven exact approved matches (two retired exposures, five non-secret patterns), no raw values. Nested archives not comprehensively scanned. Hosted secret scanning and push protection previously enabled; recheck. | M | Mapped | 07.4/07.5 |
| GAP-25 Historical tracked data classification | D08 | Activity 02 originally identified 258 tracked data/backup files needing classification; Activity 05 approved frozen CHK-11 1456 exact prohibited-object identities (not equate count to 258). No confidentiality/sanitisation certification; no deletion/history rewrite authorised. Scope of individual historic data review remains separately approved/limited. | M/O | R — approved residual | 07.4/07.7 |
| GAP-26 Rulesets | D10-A | Programme records readback of active ruleset 30628631, target main, no bypass, eleven check contexts, deletion/non-fast-forward protection and strict checks in Activity 05. Current setting not yet reverified. | A | Mapped | 07.5 |
| GAP-27 PR template | D10 | .github/pull_request_template.md five sections, explicit impact bullet format, exact labels, approval and completion gates; CHK-05/13 validate shape. | M | Mapped | 07.4/07.6 |
| GAP-28 Hosted merge controls | D10-A/D10-B | Activity 05 readback squash-only, PR required, zero mandated reviewers (single owner), thread resolution, eleven GitHub Actions checks; PR #421 matched-head squash merge and automatic branch deletion observed; current configuration to recheck. Owner acceptance procedural, not an enforced review count. | M | Mapped | 07.5 |
| GAP-29 Completion/cleanup | D12 | AGENTS mandatory housekeeping, CONTRIBUTING lifecycle/definition of completion, PR template checklist; PR #421 closure comment records clean aligned main, identical trees, one worktree, branches pruned. Current activity has the single intended branch. No automatic local cleanup claim. | P | Mapped | 07.6/07.8 |

Activity 07.3: fresh read-only Git tree/blob verification matched all 45 paths against approved Activity 06 manifest. The committed structural link parser checked 81 governed Markdown documents and 835 extracted links with zero internal target/anchor findings; all eight required owners existed and were referenced. Source version 1.5.0, schema cutoff 202610271200, Windows runtime 11.8.9, four current CI service image tags 11.8.9, eight standard CI jobs, 124 tracked test files and 21 suite directories verified. The 45 original DOC refs were reassessed individually:

| ID | Revalidation evidence and limits |
| --- | --- |
| DOC-01 | development-setup.md states .NET 8 and MariaDB 11.8; CODE-01 setup client/dump guard still requires 10.11 (source lines 20, 26). Explicit blocker, not fixed code. |
| DOC-02 | development-setup.md states CODE-02 resolver fallback and verified explicit paths/PATH; Schema-Baseline.ps1 line 86 confirms Windows 10.11 fallback. |
| DOC-03 | database-creation.md distinguishes 202606041820 historic baseline and current 202610271200; bootstrap.json agrees. |
| DOC-04 | database-creation.md current 11.8 client/server, explicit selection and separate 10.11 historical fixtures. |
| DOC-05 | Linux installation prerequisites 11.8, .NET 8, libvips, systemd; historical exceptions remain separate. |
| DOC-06 | Linux installation routine checkout uses detached latest origin/main; packaged/historical exact revision exceptions separate. |
| DOC-07 | Paired backup runbook current MariaDB 11.8 tools; separates paired recovery from full pre-upgrade archive and historical 10.11 fixtures. |
| DOC-08 | Windows upgrade contract current v1.5.0/11.8.9, agrees with central version and Windows runtime declaration. |
| DOC-09 | Windows installer recovery describes actual v1.5.0 pending marker, snapshot/isolated recovery, applicable limits instead of a candidate-only claim. |
| DOC-10 | Upgrade checklist owns reusable release and per-machine checklist; exact earlier C01-C20 checklist preserved under history. |
| DOC-11 | Current state title is version-neutral; v1.5.0 is accepted current release. |
| DOC-12 | Current state records exact release source, gate acceptance, Windows and Linux scope with link to exact release evidence. |
| DOC-13 | Original superseded C01-C20/MariaDB programme pending items corrected. New routine status lag from Activity 06 merge explicitly tracked under GAP-22: governance 06 and DOC-42 pending labels still need reconciliation. |
| DOC-14 | Current state separates accepted release, outstanding/review limitations and earlier dated operational evidence; previous full state retained. |
| DOC-15 | README fresh database canonical-only contract, subsequent migrations, link to remaining implementation limitations; no historical migration replay workaround. |
| DOC-16 | README monitoring is bespoke, default-off and opt-in ARM/ARM64 Linux; platform contract matches. |
| DOC-17 | README refers to current v1.5.0, accepted scope, not generalized earlier Windows upgrade paths. |
| DOC-18 | Root changelog directs to release notes and current state; former Linux delivery handover in history. |
| DOC-19 | RELEASE_NOTES v1.5.0 records exact approved engine/recovery/acceptance limits; unversioned earlier entries moved to an archive. |
| DOC-20 | Historical maintenance notes kept without inventing allocation to a release; current release acceptance linked. |
| DOC-21 | MariaDB programme states complete all 14 activities and Gate 3 29 November; current-state/index agree. |
| DOC-22 | Architecture current .NET 8, MariaDB 11.8, v1.5.0; props/runtime confirmed. |
| DOC-23 | Architecture current CI, schema 11.8.9 and lifecycle/browser/backup/Windows package boundaries; four CI MariaDB images 11.8.9; photo source 25 MiB and 64 million pixels. |
| DOC-24 | Temporal design current v1.5.0, C11-C14/C19 complete, upgraded/schema-only HTTP/Chromium lifecycle CI. |
| DOC-25 | CONTRIBUTING current technical, check, evidence and framework requirements; current CI limits and test inventory references. |
| DOC-26 | Migration-runner instructions distinguish current owned database and policy/process checks versus exact historical adoption; no general 10.11 prerequisite claim. |
| DOC-27 | AGENTS explicit routine Pi latest origin/main detached selection, approved historical/package exception and recovery prerequisites; platform guide owns commands. |
| DOC-28 | AGENTS permanent governance and testing integrity, completed historical programme separated from ongoing applicability. |
| DOC-29 | Testing evidence specifies disposable MariaDB 11.8.9 greenhouse CI; actual CI service images confirm. |
| DOC-30 | Dated earlier evidence separated; current testing inventory and environment distinctions explicit. |
| DOC-31 | Verified 124 tracked test paths across 21 suite directories, eight standard and three governance jobs; historical manual workflow separate. |
| DOC-32 | WindowsSandbox README preserves historical v1.4.1 default and explicit CandidateSha256/CandidateRevision for v1.5.0 or approved candidate; no claim of changed fixture. |
| DOC-33 | LinuxAcceptance README historical Debian12/10.11.19 default, --target Debian13/11.8.9 disposable guest; native versus emulated distinctions retained. |
| DOC-34 | Testing evidence explicitly identifies optional nightly_native_windows.py fixed 10.11 tools as historical test limit, not normal current Windows runtime. |
| DOC-35 | Test inventory and SharedBrowser README distinguish source fixtures, packaged acceptance, native Pi, remote Chromium and live operations. |
| DOC-36 | Index prioritises general release/user/developer tasks; owner's bespoke Pi and monitoring section separate. |
| DOC-37 | Current photo handling and installer recovery in task/application references, not superseded History. |
| DOC-38 | Index current v1.5.0 evidence and completed 14-activity programme; history points to retired evidence. |
| DOC-39 | Map Block 2 owner remains current operator guide; November acceptance scope and no new operational claim explicitly bounded. |
| DOC-40 | Map covers release, upgrade, recovery, platform guides, tests, historical evidence and current-state/ownership relationships; 8 required owners present and referenced. |
| DOC-41 | Historical October handover and validation JSON relocated into history; exact approved new blobs and removed paths confirmed. |
| DOC-42 | Missing manifest name preserved as historic reference rather than active broken link; single prior exception removed; fresh governed link check zero findings. No invented manifest. |
| DOC-43 | Index/map/paired runbook link to full pre-upgrade archive capture and rollback sections; checker resolves links/anchors. |
| DOC-44 | Four former paths retired to history with replacement blobs; earlier dated maintenance retained at stable paths, scope labelled. |
| DOC-45 | History index and map separate dated measurements, past pending requirements, current authority and active procedures; current state owns outstanding work. |

Seven committed Word packages and retained reviewed DOCX/PDF hashes exactly matched the final Activity 06 evidence. ZIP integrity verified; all members except word/document.xml unchanged from earlier originals; 78 previously visually reviewed pages and 90 image instances preserved. No new rendering, screenshots, device test or claim of external link availability. The newer Activity 06 status lag (GAP-22/DOC-13) is reconciled by the current-state and programme changes in this activity. GAP-25 remains an explicitly accepted frozen historical inventory, not sanitisation evidence.

### Activity 07.4-07.5 automated and hosted enforcement

At baseline, 18 existing regression tests passed and 40 targeted probes passed on the DEV PC with exit 0, zero failed/blocked. The assistant environment initially blocked two Bash parser executions; the complete DEV PC run validated both clean and invalid Bash. In-memory source overlays and temporary synthetic Git fixtures did not modify the actual branch, private settings, collections or live systems. Targeted diagnostic and advisory parser tests use synthetic reports (not new builds or external advisory queries); the actual pinned Gitleaks scanner both accepted clean synthetic history and detected one non-credential synthetic pattern, emitting only metadata. Reuse Activity 06 successful hosted actual builds/scans and normal application CI, rather than claiming a new release test.

| Check | Targeted positive/negative evidence |
| --- | --- |
| CHK-01 | Baseline passes; synthetic unsupported SDK rejected. |
| CHK-02 | Three exact existing approved runtime findings; changed Windows runtime rejected. |
| CHK-03 | Zero baseline links; broken link rejected. |
| CHK-04 | Baseline owners mapped; missing authoritative reference rejected. |
| CHK-05 | Actual web change routed; complete body accepted; missing and inaccurate dispositions rejected; DG-07-F01 standalone runner finding corrected in 07.6. |
| CHK-06 | Baseline versions aligned; unaligned release heading rejected. |
| CHK-07 | Real committed whitespace diff and synthetic compiler/style diagnostics rejected; zero approved quality exceptions. |
| CHK-08 | Python, PowerShell, Bash clean and malformed syntax probes passed on DEV PC. |
| CHK-09 | Valid clean NuGet report accepted; synthetic transitive and Python advisories detected; no-source/skipped reports rejected. |
| CHK-10 | Actual pinned scanner clean and synthetic pattern tests, metadata only; seven exact previously approved history findings retained. |
| CHK-11 | Frozen 1456 exact identities; new prohibited path, changed old object and expanded exception record rejected; nonexpanding record accepted. |
| CHK-12 | Baseline unchanged, altered migration and weakened schema hook rejected; actual schema tests remain in CI. |
| CHK-13 | Missing field and unsupported classification rejected; substantive owner acceptance is procedural. |

Activity 07.5 authenticated read-only owner API readback: public repo default main; squash-only and automatic branch deletion unchanged; single active Protect main ruleset 30628631, exactly refs/heads/main, no bypass, deletion/non-fast-forward protection, pull request required, review thread resolution, strict up-to-date status checks. Zero approving reviewers remains approved single-owner model; owner acceptance is procedural. All 11 required contexts from Actions app 15368 match the 8 normal plus 3 governance source job names exactly. Vulnerability-alerts GET exit 0; Dependabot security fixes enabled, not paused; secret scanning and push protection enabled; non-provider patterns/validity checks disabled as approved. CodeQL default setup configured weekly, standard runner, remote threat model, default suite; exact merge analyses C#, C/C++, JavaScript/TypeScript, Actions each 0, Python 5, no analysis error/warning. Open alerts 9-13 unchanged from previous disposition; #420 remains open follow-up. No changes to hosted settings, alert dismissal, live tests or actual prohibition bypass attempted.

### Activity 07.6 synthetic scenarios and correction

Ten dry runs of the agreed work classes against actual route/PR form functions and previous targeted probes. These are neither authorised application changes nor actual new features. Initial nine conforming, S06 partial; correction approved under DG-07-F01. Required owner review/material approval remains an independent procedural gate.

| Scenario | Evidence and boundary |
| --- | --- |
| S01 Minor document | One required disposition; complete synthetic form accepted; actual source/wording check remains. |
| S02 Application feature | Nine dispositions including both affected Word plant guides; existing Razor/edit and browser/lifecycle tests selected, no actual feature implemented. |
| S03 Shared photo functionality | Eleven dispositions including both Word guides, photo owner and test inventory; existing PhotoPipeline and native/deletion/recovery tests selected, no new duplicate implementation. |
| S04 Database migration | Five core required dispositions; new later synthetic migration plan, applied history and schema guard protected; actual isolated recovery/migration checks remain required. |
| S05 Dependency/runtime | Thirteen dispositions including development, testing, platforms and notices; .NET 8, approval, actual lock/security/licence/platform evidence remain required. |
| S06 Missing impact | Ordinary web source change without dispositions rejected. Initially standalone feature runner had zero required paths and no finding. Approved DG-07-F01 corrected exact-path routing. Actual authoritative map now requires CONTRIBUTING and testing-evidence; two omitted dispositions detected and complete synthetic form accepted. |
| S07 Incomplete PR | Missing classification rejected. |
| S08 Baseline expansion | Exact copied baseline plus added exception rejected. |
| S09 Credential/prohibited artifact | Prohibited path rejected; actual pinned scanner synthetic test passed in 07.4. |
| S10 Completion | Form permits an explicit pending owner acceptance (intended); no authority to merge. Actual PR #421 evidence demonstrates approval, match-head squash, CI, tree-equivalence, clean aligned main, cleanup and closure. |

DG-07-F01 candidate comparison across 2627 tracked paths confirmed exactly one routing change (scripts/run-feature-checks.py); no other route changed. The actual authoritative map supplies two document requirements. All 20 checker regressions passed on the candidate and again on DEV PC after owner applied checksum-verified four-path patch (32 insertions/2 deletions, whitespace passed); includes two new tests for exact route and missing-disposition rejection/complete-record acceptance. S06 correction is locally verified; final committed/hosted results still pending. No exception, application, underlying feature-test script, dependency or workflow change.

### Activity 07.7 local findings and acceptance recommendation

All 29 governance gaps and 45 original DOC findings assessed, seven Word guides verified, all 13 control areas exercised and inspected hosted settings match approved configuration. The one newly found routing gap corrected and tested locally. GAP-22 status lag reconciled here; GAP-25 frozen historical identities remain approved residual. Semantic correctness, genuine approval, complete routing of every future change, architecture/reuse review, security completeness and installed/device/operational acceptance cannot be certified solely by CI. Keep CODE-01/CODE-02, separate issue #420, historical credential/data baseline dispositions, earlier illustrative screenshots, unavailable historical delivery manifest and manual historical workflow not re-run as previously accepted/documented. No sanitisation claim, no new operational work, no new costs. No fresh application release or deploy required.

Recommendation: submit exact scoped correction and evidence for final local committed validation, hosted CI/Governance/CodeQL and owner independent review/acceptance. Do not mark 07 accepted or complete before owner approval, squash merge, post-merge CI and housekeeping. Activity 08 final programme acceptance/closure is a separate gate.


### Activity 07 closure (27 December 2026)

Owner [accepted Activity 07 and authorised squash merge](https://github.com/rayfeeney/OrchidApp/pull/422#issuecomment-8126949414). Exact head 8d65e80a5aaaee8201dc0bd4f9f28626622f1453: mandatory local schema-export hook passed without schema changes; six approved paths verified; committed structural check passed with zero unapproved findings; all 20 checker regressions and 17 hosted PR checks passed. All 40 enforcement probes passed on the DEV PC before the narrow DG-07-F01 correction; the two added regressions verified the corrected scenario. Squash merge 8476f3da907f061d490b68f0fea3f030279db1ea, identical tree c6ae2dfba91693445ac46c3a2fbdaca6781085e3. Post-merge [CI](https://github.com/rayfeeney/OrchidApp/actions/runs/52149583088), [Governance](https://github.com/rayfeeney/OrchidApp/actions/runs/52149583074) and [CodeQL](https://github.com/rayfeeney/OrchidApp/actions/runs/52149582845) succeeded. The initial governance attempt built all 14 projects but CHK-07 analyzer verification was blocked; zero reported findings did not constitute a pass. A failed-job rerun completed all governance checks without repository or baseline changes or bypass. The cause was not established; the workflow retained structured results, not the analyzer command log. Review per existing contribution rules if the failure recurs. Owner verified identical trees, removed the local and remote development branch, pruned references and confirmed clean aligned main with one worktree. [Formal closure record](https://github.com/rayfeeney/OrchidApp/pull/422#issuecomment-8127240138). Earlier pending statements describe historical stages, not unfinished Activity 07 work.

## Activity 08 - final programme acceptance and closure

Owner authorised Activity 08 and confirmed clean main and origin/main at 8476f3da907f061d490b68f0fea3f030279db1ea before creating docs/activity-08-programme-closure. Classification: significant controlled programme closure, documentation only. Owner approved DG-08-D01 through DG-08-D06:

| Decision | Approved disposition |
| --- | --- |
| DG-08-D01 | Accept existing Activities 01-07 completion evidence; no unnecessary repeat of earlier validation. |
| DG-08-D02 | Preserve outstanding findings, exact approved exceptions and limitations with their existing dispositions. |
| DG-08-D03 | All approved development governance requirements remain permanent for human and AI-assisted development. |
| DG-08-D04 | Reconcile this programme, current state and testing evidence in three existing files; no duplicate standards or new repository documents. |
| DG-08-D05 | No changes to automated controls, hosted settings, technical standards, baselines or required pre-commit hook. |
| DG-08-D06 | Obtain final owner programme acceptance; validate and squash merge the documentation-only PR; record actual post-merge checks and housekeeping in its closure record. |

### Final review of delivery and limitations

Activities 01-03 were accepted as recorded above. Activities 04-07 each have accepted PR and completed closure evidence: #418, #419, #421 and #422. All 29 governance gaps were assessed: 27 mapped at Activity 07 baseline, GAP-22 status lag reconciled through the Activity 07/08 closure records, and GAP-25 retained as an approved residual. Mapped controls are not universal machine enforcement. All 45 original documentation findings were reassessed within their agreed dispositions; seven Word guides were updated and visually checked in Activity 06 (78 pages, 90 preserved embedded image instances) and their exact identities verified in Activity 07. The thirteen control areas and ten synthetic development scenarios were exercised; DG-07-F01 corrected the one routing gap found. The actual hosted settings were read back in Activity 07, including eleven required Actions checks, squash-only PR merging, no bypass actors, automatic remote branch deletion, dependency alerts/security updates, secret scanning/push protection and additional CodeQL monitoring. CodeQL is not a twelfth required status context. Owner acceptance remains procedural under the approved single-owner model. No new hosted configuration readback, application feature, release, live operational test or additional expenditure is claimed for this reconciliation.

Outstanding work remains owned by [current state](../current-state.md), not this closed programme's historical stage tables. CODE-01/CODE-02 remain unresolved; [issue #420](https://github.com/rayfeeney/OrchidApp/issues/420) remains a separate operational credential-storage review. Five previously assessed Python CodeQL alerts (9-13) were open at the last authenticated readback; retain the individual synthetic-fixture, valid finding and false-positive assessments, not a blanket dismissal or security certification. The three approved CHK-02 runtime findings, 1456 frozen CHK-11 object identities and seven exact CHK-10 history matches remain unchanged; CHK-03 and quality baselines contain no approved findings. DOC-42 was resolved and its one structural exception removed in Activity 06. Retain the existing historical data/credential, illustrative screenshot, unavailable historical manifest, unexecuted manual historical workflow and previously accepted release/operational limitations. No new remediation, baseline expansion, history rewrite or sanitisation claim is authorised. The initial Activity 07 post-merge analyzer blockage is recorded above; successful rerun does not establish its cause.

### Ongoing governance and final acceptance gate

[AGENTS.md](../../AGENTS.md), [CONTRIBUTING.md](../../CONTRIBUTING.md), the [documentation map](../documentation-map.md), [testing evidence](../testing-evidence.md) and the applicable technical/operational contracts remain authoritative for every future contribution. Apply the established classification, lifecycle, reuse, material approval, documentation impact, evidence, testing, security, release and completion requirements proportionately. The [governance suite](../../tests/Governance.Checks/README.md) and existing application CI remain mandatory; failed or blocked checks are not passes. Standards, tools, thresholds and exceptions require the existing controlled change process. Repository rules and owner judgement are complementary; do not infer actual approval or semantic correctness solely from automated checks.

The final Activity 08 PR delivering this section is the authoritative acceptance and closure record (identifiable from the merge commit in Git history). Required gates: exact three-file reviewed scope; applicable local checker and mandatory hook results; all required hosted checks and applicable CodeQL; independent owner review and explicit programme acceptance on the exact PR head before squash merge; successful post-merge verification; verified squash-tree equivalence, removal of completed local/remote development branches, pruned references, clean main aligned with origin/main and one worktree; final PR closure comment linking actual evidence. The owner approval of DG-08-D01 through DG-08-D06 authorises the reconciliation, not the final merge. Programme closure takes effect only when the delivering PR records all these gates, not upon drafting this section. Do not create a further commit merely to record the final commit's own merge hash or post-merge results. Retain outstanding items separately and do not reopen completed activities without new evidence or approved scope.
