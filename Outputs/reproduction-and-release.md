# Reproduction and reviewed release

## Public access and current verification

The repository is public; source files, retained evidence, and issue discussions can be read without collaborator access. Starting a new GitHub Actions run still requires repository permissions; other reviewers can fork the repository or use the local route.

Ashley Samuda initiated [run 46156606376](https://github.com/AdamSoto-CyberFellow/MobileSecurity-Group6-trust-me-once-android/actions/runs/46156606376) at commit `a1e0103` on November 28 and independently inspected all four priority controls ([record](https://github.com/AdamSoto-CyberFellow/MobileSecurity-Group6-trust-me-once-android/issues/20#issuecomment-7241558435)). This later verification is separate from the November 11 evidence and November 18 frozen export below.

## Historical freeze and provenance

| Role | Exact reference |
|---|---|
| Reviewed source snapshot | `3269c1a1159754c50fd538c2bb7f230b29ad6889` (November 18 consolidation; earlier snapshot `b928dab`) |
| Snapshot tree | `d8587722bb30a76228ba5ded33f93bcd8114711a` |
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

Use a clone of this public repository, a supported API 33 emulator host and JDK 17. The scripts uninstall BankDemo and clear synthetic app data; use a dedicated test emulator with one device attached. Keep Gradle 8.9, AGP 8.6.1 and Kotlin 1.9.24. Do not accept automatic toolchain upgrades just to reproduce this snapshot.

```sh
git clone https://github.com/AdamSoto-CyberFellow/MobileSecurity-Group6-trust-me-once-android.git
cd MobileSecurity-Group6-trust-me-once-android
git checkout 3269c1a1159754c50fd538c2bb7f230b29ad6889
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

From a complete checkout containing Outputs:

```sh
python3 Outputs/verify-evidence.py
python3 Outputs/package-release.py --destination work/submission-release
```

To refreeze after a reviewed source change, run `python3 Outputs/freeze-source.py <commit>` and set `FROZEN` in package-release.py to the same commit. The packager checks the frozen snapshot against source-inventory.json, then exports reviewed source, setup/workflows, the original closeout and NFC comparison evidence, and Outputs. It excludes Git history, local working files, user archives, infrastructure-failure archives and unrelated historical evidence sets. It preserves original included bytes, produces per-file SHA-256 and ZIP SHA-256 manifests, and extracts/checks its own result. The intentionally public demo keystore and Gradle wrapper JAR are required build inputs and remain included. Their purpose/password is already documented in android/app-signing/README.md; they are not personal signing credentials. No other keys are whitelisted.

The export is a historical, reproducible source/evidence snapshot. It is not automatically regenerated when documentation on main changes. Keep the original ZIP and hashes intact; use a newly reviewed source inventory and a new output directory for a new release. Reviewers can now read the public source and evidence links directly.

## Historical acceptance checklist

- [x] Source/evidence references and Git object inventory frozen.
- [x] Public-host and historical default-host behavior distinguished.
- [x] Browser/cloud and Java 17 routes consolidated.
- [x] Existing raw evidence retained with original provenance/hashes.
- [x] Curated export logic excludes history and unrelated files.
- [x] Obsolete branches reconciled against main; unique work preserved; branch tips recoverable from PR refs ([record](../docs/branch-reconciliation.md)).
- [x] Full export produced from the refrozen source and checked from a clean clone (see [validation report](validation-report.md)).
- [x] Fresh API 33 runtime reproduction initiated and independently inspected by Ashley on November 28; see the current verification record above.
- [x] Independent evidence review is recorded under #20. Issue closure and instructor acceptance are separate from the observed verification results.
- [x] Repository published publicly by its owner on December 2.
- [ ] Isha confirms final source/evidence access and final submission links.

The checklist preserves the historical export context; current public access does not change the source or outcomes of earlier experiments.
