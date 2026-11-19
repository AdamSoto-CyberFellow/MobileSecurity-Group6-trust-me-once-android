# Validation and preserved release

## November 18, 2026: consolidation rebuild

Frozen source `3269c1a1159754c50fd538c2bb7f230b29ad6889`; Outputs snapshot `8445d5c710a6c347b1e2bdb433a8eaf869ab5582`.

### Completed checks

- `freeze-source.py` regenerated the earlier `b928dab` inventory byte for byte before writing the new 583-file inventory, so the freeze method is unchanged.
- From a fresh clone of the consolidation branch: Python helpers compiled; `verify-evidence.py` passed (240 retained software archive files and 8 phone files hashed; 12 matrix cases, 4 priority controls, 4 exclusions).
- `package-release.py` produced 346 files. Frozen Git object IDs and sizes matched; the ZIP was extracted and every included byte compared.
- The extracted ZIP passed its own RELEASE-SHA256SUMS and `verify-evidence.py`.
- The extracted ZIP was scanned for email addresses, private-key headers and common token prefixes; none found. The only key material is the published demo keystore documented in `android/app-signing/README.md`.
- Supplementary run 40584208148 files matched their source branch Git objects before being archived.

ZIP SHA-256: `121035d092a069fe815467ae94b0822e93da4afe1e30c443ad2f47e4e30286ea`.

- Fresh API 33 reproduction workflow: run 44381300859 (two attempts, documentation-only change) failed ROUTE-customScheme because the OS chooser stayed open after EvilDemo was picked. The other 15 cases passed. These are harness failures, not security results. With the chooser wait fix (PR #28), run [44390749915](https://github.com/AdamSoto-CyberFellow/MobileSecurity-Group6-trust-me-once-android/actions/runs/44390749915) built all flavors against the public host and passed all 12 matrix cases and four priority controls. That run is agent-initiated CI, not teammate verification, and its artifacts are not added as canonical evidence.

These are integrity and packaging checks plus CI runs. No new local Android build was run in this environment, and none of this is independent human sign-off.

## November 16, 2026: first candidate (superseded)

Preparation commit `752bb133d9efe42ce2e32658c4dbd42a121b6e32`, [PR #26](https://github.com/AdamSoto-CyberFellow/MobileSecurity-Group6-trust-me-once-android/pull/26), [validation run 43895837589](https://github.com/AdamSoto-CyberFellow/MobileSecurity-Group6-trust-me-once-android/actions/runs/43895837589). 341-file ZIP from source `b928dab`, SHA-256 `c7745731b315cb5f4aae565a891308716baed7a4dfb8d5ee2044584f474f869e`. All 273 retrieved text files matched frozen Git blob IDs, manifests passed, and the sixteen case-index links resolved. The ZIP remains retrievable from commit `f0dfc6a`.

## Remaining checks

- Visually review `evidence-viewer.html` in a browser before recording.
- Human recording and audio review (#22), independent teammate runtime sign-off (#8, #20), shared-document integration and the scope/access decision (#18), and teammate acceptance of the package (#24) remain pending.
