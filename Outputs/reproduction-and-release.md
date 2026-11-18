# Reproduction and reviewed release

## Freeze and provenance

| Role | Exact reference |
|---|---|
| Reviewed source snapshot | `66f4298050693714a1bd335b46123c10d4cbbca8` (November 18 consolidation; earlier snapshot `b928dab`) |
| Snapshot tree | `151aa03c56cd6cd7e18579b11d983bafa6f9e3a5` |
| Historical November 11 measured source | `0ec4924d79abd7720aaa91a604771ca96dd85d89` |
| Successful measured workflow | [43107646565](https://github.com/AdamSoto-CyberFellow/MobileSecurity-Group6-trust-me-once-android/actions/runs/43107646565) |
| Durable retained evidence | `experiments/evidence/closeout-43107646565/` with original SHA256SUMS |
| Current preparation/release commit | Recorded as `outputs_commit` in the ZIP's RELEASE-PROVENANCE.json |

The source that produced the historical observations is not relabeled as the preparation commit. The snapshot includes later harness recovery changes for a System UI setup dialog. Infrastructure-only failed attempts remain separate; zero completed cases do not become resistance findings.

## Simplest browser/cloud route

With authorized repository access, open **Actions → Fresh API 33 App Links and authorization reproduction → Run workflow**. Select the reviewed branch/commit through its branch. Confirm the run's checkout SHA, rather than assuming it matches a document. The committed workflow uses Ubuntu 24.04, Temurin Java 17, a fresh Pixel 2 Google APIs x86_64 Android 13/API 33 emulator, API 34 compile SDK and Build Tools 34.0.0. It builds all four flavors and EvilDemo against `adamsoto-cyberfellow.github.io`, verifies OS App Links, runs priority controls and the twelve-case matrix. No local Android Studio or new phone APK installation is necessary.

Inspect the build logs, `app-links/status.json`, `PRIORITY-SUITE-STATUS.json`, `MATRIX-SUITE-STATUS.json`, initial/final captures and per-case Logcat. Download `fresh-api33-<run-id>-<attempt>` promptly and preserve reviewed bytes plus hashes in the repository or approved submission package. Artifacts expire after 90 days; they are not the permanent reference. The separately uploaded NFC phone kit is unnecessary for the software reproduction.

A new workflow run is new automation, not automatic independent human sign-off. Do not replace historical data with new results unless the new evidence is reviewed and source/run provenance is retained.

## Supported local route

Use an authenticated clone, a supported API 33 emulator host and JDK 17. The scripts uninstall BankDemo and clear synthetic app data; use a dedicated test emulator with one device attached. Keep Gradle 8.9, AGP 8.6.1 and Kotlin 1.9.24. Do not accept automatic toolchain upgrades just to reproduce this snapshot.

```sh
git clone https://github.com/AdamSoto-CyberFellow/MobileSecurity-Group6-trust-me-once-android.git
cd MobileSecurity-Group6-trust-me-once-android
git checkout 66f4298050693714a1bd335b46123c10d4cbbca8
# Select an installed JDK 17 in JAVA_HOME before continuing.
java -version
export BANKDEMO_LINK_HOST=adamsoto-cyberfellow.github.io
(cd android && bash gradlew --version)
(cd android && bash gradlew assembleDebug -PlinkHost="$BANKDEMO_LINK_HOST" --no-daemon)
adb devices -l
bash automation/scripts/check-android-setup.sh
# Copy tracked evidence aside before new experiments; use a separate clean worktree.
python3 automation/scripts/verify-app-links.py
python3 automation/scripts/run-priority-suite.py
python3 automation/scripts/run-matrix-suite.py
```

The new run must record its own timestamp, exact source, fingerprint, commands and observations. Fresh signed links are time-sensitive; use `automation/scripts/sign-link.py`, with the public-host environment variable set, rather than replaying historical signatures. Sign in as alice before forged-signature and valid positive-control tests. Authentication is checked first; a signed-out forged request will correctly fail with not_authenticated rather than isolating signature validation.

For byte-for-byte historical implementation comparison, check out measured source `0ec4924d79abd7720aaa91a604771ca96dd85d89` in a separate worktree. Do not claim the later harness and old source are identical. Historical evidence can be reviewed offline using `python3 Outputs/verify-evidence.py` from the preparation branch.

## Host boundary

Default builds use `bankdemo.test`. The historical default-host verification failed. Building with `-PlinkHost=adamsoto-cyberfellow.github.io` and exporting the same `BANKDEMO_LINK_HOST` selects the public-host reproduction. Genuine `pm get-app-links` verified output is required for verified-routing claims. Manual handler selection or forced package-manager state is not proof. Emulator results do not establish a phone's domain verification.

## Curated export

From a complete authenticated checkout containing Outputs:

```sh
python3 Outputs/verify-evidence.py
python3 Outputs/package-release.py --destination work/submission-release
```

To refreeze after a reviewed source change, run `python3 Outputs/freeze-source.py <commit>` and set `FROZEN` in package-release.py to the same commit. The packager checks the frozen snapshot against source-inventory.json, then exports reviewed source, setup/workflows, the original closeout and NFC comparison evidence, and Outputs. It excludes Git history, local working files, user archives, infrastructure-failure archives and unrelated historical evidence sets. It preserves original included bytes, produces per-file SHA-256 and ZIP SHA-256 manifests, and extracts/checks its own result. The intentionally public demo keystore and Gradle wrapper JAR are required build inputs and remain included. Their purpose/password is already documented in android/app-signing/README.md; they are not personal signing credentials. No other keys are whitelisted.

The export is a **candidate for team release review**, not an assertion that an instructor accepted a private alternative. No visibility change or new reviewer permission is made by these scripts. Private GitHub links require existing access; Isha/Ashley should verify their own access. A grader who lacks access needs the ZIP via the approved course submission route or team-approved repository access.

## Acceptance checklist

- [x] Source/evidence references and Git object inventory frozen.
- [x] Public-host and historical default-host behavior distinguished.
- [x] Browser/cloud and Java 17 routes consolidated.
- [x] Existing raw evidence retained with original provenance/hashes.
- [x] Curated export logic excludes history and unrelated files.
- [x] Obsolete branches reconciled against main; unique work preserved; branch tips recoverable from PR refs ([record](../docs/branch-reconciliation.md)).
- [x] Full export produced from the refrozen source and checked from a clean clone (see [validation report](validation-report.md)).
- [ ] Clean build/runtime reproduced by a teammate.
- [ ] Independent human sign-off accepted under #20; results review accepted under #19.
- [ ] Team scope and publication/private-export decision recorded under #18.
- [ ] Isha confirms final source/evidence access and final submission links.

No public publication or visibility change is authorized by a checklist item alone.
