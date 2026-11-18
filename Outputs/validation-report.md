# Validation and preserved release

## November 18, 2026: consolidation rebuild

Frozen source `66f4298050693714a1bd335b46123c10d4cbbca8`; Outputs snapshot `df2b1e40b789ac4e50757760bfaae9556d67705c`.

### Completed checks

- `freeze-source.py` regenerated the earlier `b928dab` inventory byte for byte before writing the new 583-file inventory, so the freeze method is unchanged.
- From a fresh clone of the consolidation branch: Python helpers compiled; `verify-evidence.py` passed (240 retained software archive files and 8 phone files hashed; 12 matrix cases, 4 priority controls, 4 exclusions).
- `package-release.py` produced 346 files. Frozen Git object IDs and sizes matched; the ZIP was extracted and every included byte compared.
- The extracted ZIP passed its own RELEASE-SHA256SUMS and `verify-evidence.py`.
- The extracted ZIP was scanned for email addresses, private-key headers and common token prefixes; none found. The only key material is the published demo keystore documented in `android/app-signing/README.md`.
- Supplementary run 40584208148 files matched their source branch Git objects before being archived.

ZIP SHA-256: `a479ca46f05d9e5c8a7d22d0a9b02a39eee4481ce83e73c9dc04e7bad174842d`.

These are integrity and packaging checks. The PR's GitHub Actions runs are recorded on the PR. No new local Android build was run in this environment, and none of this is independent human sign-off.

## November 16, 2026: first candidate (superseded)

Preparation commit `752bb133d9efe42ce2e32658c4dbd42a121b6e32`, [PR #26](https://github.com/AdamSoto-CyberFellow/MobileSecurity-Group6-trust-me-once-android/pull/26), [validation run 43895837589](https://github.com/AdamSoto-CyberFellow/MobileSecurity-Group6-trust-me-once-android/actions/runs/43895837589). 341-file ZIP from source `b928dab`, SHA-256 `c7745731b315cb5f4aae565a891308716baed7a4dfb8d5ee2044584f474f869e`. All 273 retrieved text files matched frozen Git blob IDs, manifests passed, and the sixteen case-index links resolved. The ZIP remains retrievable from commit `f0dfc6a`.

## Remaining checks

- Visually review `evidence-viewer.html` in a browser before recording.
- Human recording and audio review (#22), independent teammate runtime sign-off (#8, #20), shared-document integration and the scope/access decision (#18), and teammate acceptance of the package (#24) remain pending.
