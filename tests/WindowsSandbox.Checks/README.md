# Windows Sandbox release acceptance

Run from the OrchidApp repository on the Windows DEV PC. Each run creates a new Sandbox with networking and clipboard sharing disabled. It shares only a read-only test input directory and a separate writable evidence directory. The guest refuses an existing OrchidApp installation, existing collection state or occupied ports.

## Select the exact release identity

The default installer hash still selects the pinned published v1.4.1 (MariaDB 10.11) historical baseline. To exercise v1.5.0 or another explicitly approved package, supply **both** `-CandidateSha256` and `-CandidateRevision` from its verified package/source identity, even if the package has since been published. This does not change the pinned specimen or optional previous v1.4.0 installer hash. Record the harness revision separately. See [Activity 14 v1.5.0 exact artifact and acceptance evidence](../../docs/testing/activity-14-release-acceptance.md); the Windows 11 x64 release is unsigned, bundles 11.8.9 and passed the documented clean, separate restore and historical upgrade/rollback checks.

Prepare these inputs:

- The pinned v1.4.1 Windows installer (default historical baseline) or an explicitly identified package as above, and the sanitised v1.4.0 specimen identified in the [Activity 05 record](../../docs/testing/activity-05-review.md). Optionally supply the exact published v1.4.0 installer to exercise the historical application upgrade in a second fresh Sandbox. The harness checks installer and specimen hashes, including the explicit SHA-256 when supplied, and checks the staged copies again inside Sandbox.
- Synthetic large JPEG and HEIC images, such as 5120 × 3840.
- A self-contained x64 Windows Python 3.9+ directory with its standard library and the [pinned Playwright requirements](../SharedBrowser.Checks/requirements.txt) installed under `Lib/site-packages`. A virtual environment that points to a host Python path is unsuitable. Prepare a separate browser directory with `PLAYWRIGHT_BROWSERS_PATH` set and run `python -m playwright install chromium` on the host. Stage only the required runtime and test inputs.

```powershell
pwsh ./tests/WindowsSandbox.Checks/New-SandboxRun.ps1 -Installer <published-exe> -Specimen <specimen-zip> -Jpeg <large-jpeg> -Heic <large-heic> -PythonRoot <portable-python> -BrowserRoot <chromium-directory> -Launch
```

Omit `-Launch` to generate the configuration only. Add `-PreviousInstaller <published-v1.4.0-exe>` to create a historical upgrade run. Close each Sandbox after its report is written. The script does not remove the host evidence directory.

The clean run installs the release, verifies the launcher-owned web and database listeners, restores the exact specimen through the launcher, runs the shared Chromium suite, creates and validates a managed backup, restarts and reopens the browser witness, restores the generated backup, and checks media and uninstall preservation. The upgrade mode stages the historical specimen through the known offline restore path before installing the selected package over it. The tested v1.4.1 and v1.5.0 packages were unsigned; verify actual signing status for another release. Record any host security policy that prevents the installer from running.

Inspect `report.json`, `browser.log`, installer logs and the launcher log under the emitted evidence directory. A failed or incomplete stage does not establish acceptance. The launcher run exercises local ZIP restore and an in-place round trip in the disposable Sandbox. Separate-target restoration uses the handoff below. Provider-specific OneDrive evidence remains a separate check. The default pinned baseline is an application upgrade on the packaged 10.11 runtime. With the explicit v1.5.0 identity the separate historical run exercised the 10.11.16 to 11.8.9 engine upgrade. See Activity 14 for the actual results and limitations.

## Historical first published-package run (26 November 2026)

On 26 November 2026, the verified v1.4.1 installer deployed successfully in Windows Sandbox. The launcher reported `1.4.1+build.0.5dc488812872b60e8655a67b5ef4676347b5e47a` and bundled MariaDB `10.11.16`. The fresh database reached readiness and the application opened. The automatic safety backup failed because Windows PowerShell could not load `Microsoft.PowerShell.Archive` for `Expand-Archive` in the packaged backup contract. The first harness revision then timed out waiting for the launcher window. The harness now checks readiness and backup outcome separately and records a module-load diagnostic when this failure recurs.

Specimen restore, shared browser writes, backup round trip, uninstall and historical upgrade were not verified in that run. Keep the original Sandbox logs and treat the underlying module-load cause as unverified until reproduced with the additional diagnostic.

For an explicitly identified package (including an unpublished candidate), pass both `-CandidateSha256` and `-CandidateRevision` from its build evidence. A candidate uses a separate identity from the pinned published installer. In a historical upgrade test only, `-PreviousArchiveModuleRoot` can stage a complete module for the previous installer. The guest clears the module path override before installing or running the candidate.

## Validated candidate run

On 27 November 2026, the unpublished installer built from `0b66cd4851fcf19d26ba47739e3c2503cbaf33ef` passed the clean Windows Sandbox run. Its SHA-256 was `6f53620ef0e473ab2b134bbdc37e2bb03dbd2004fa9c800998acf3463aca808a`. The harness revision was `d412708`, the guest was Windows 11 build 26100 x64, and the bundled server was MariaDB 10.11.16. No archive-module overlay was used. Run `20261127T184938Z-d19b65df` records startup, launcher Open, specimen restore, Chromium plant and large photo writes, managed backup and archive validation, restart, launcher backup round trip, and uninstall preservation. The verified round-trip ZIP hash was `b07bd4f5897bcc7d692a499f570c1f289d35d25372e20fa4c118b2abb9395d92`. The uninstaller removed the application files, and the persistent file hashes matched before and after uninstall.

Historical run `20261127T171213Z-08efd88b` used the published v1.4.0 installer and restored the exact historical specimen before upgrading to the same candidate. The old installer used the test-only archive module overlay. The candidate ran without it. The installer verified its pre-install recovery snapshot, the upgraded app opened, all 20 specimen media hashes matched, the shared browser checks passed and the launcher created a backup. The run stopped when the harness could not dismiss the backup-success dialog. The later clean run verified the corrected dialog handling. Local reports and logs are retained under the run evidence directories.

These are the historical unpublished candidate results. At that checkpoint provider-specific OneDrive acceptance and the published-package Windows baseline were outstanding. Later acceptance is recorded in the [completed programme](../../docs/testing/automated-testing-mariadb118-plan.md) and [Activity 14](../../docs/testing/activity-14-release-acceptance.md); provider-specific results are not inferred from Sandbox local ZIP tests.

## Separate-target restoration

Use `-RetainRoundTrip` on a source session to copy its validated launcher backup and `round-trip.json` witness into that run's evidence directory. The report records the archive checksum, test plant, complete media inventory and launcher settings hash. The handoff contains restored specimen data and should stay in the local ignored evidence directory.

After the source run passes, close that guest. Run the same command in a new Sandbox with `-RoundTripEvidence <source-evidence-directory>` in place of `-RetainRoundTrip`. The host verifies the ZIP checksum before staging. The destination verifies it again, restores via the launcher, restarts, reopens the source plant and photos with Chromium, and compares the media inventory and settings hash. Keep both reports together.

On 27 November 2026, source run `20261127T193811Z-97c0bdaf` and destination run `20261127T200710Z-1f049895` both passed at harness revision `7979cce` using the candidate identified above. The destination was a freshly installed guest. The launcher restored source backup SHA-256 `f4ed52c3fcf6f68b61fa6b7764429aee3d87e6bd4d54dc527d820f821e1aa534`. After restart, the shared Chromium check reopened the source plant and its photos. The full media inventory and launcher settings hash matched. The destination launcher shut down cleanly. The reports and the verified backup are retained locally.

## MariaDB 11.8 clean candidate

On 28 November 2026, the initial MariaDB 11.8.9 candidate provisioned its schema and reached readiness. Startup backup then failed because Windows PowerShell promoted the client warning on standard error to an error. The rebuilt unsigned candidate (parent revision `0998a0f` plus the warning-handling changes) had SHA-256 `cc3c175cb7896474d0bd3b30a19abe470ff1b92a8f3004d6bb6ad9f8804ae1aa`. Run `20261128T130859Z-fde41225` passed installation, readiness, launcher specimen restore, browser writes and photos, managed backup, restart, round-trip integrity and uninstall preservation. The known successful setup warning was routed to the launcher diagnostic file. At this candidate checkpoint existing-installation engine upgrade was still separate. The later exact v1.5.0 historical Windows upgrade and independent offline rollback are recorded in [Activity 14](../../docs/testing/activity-14-release-acceptance.md).
