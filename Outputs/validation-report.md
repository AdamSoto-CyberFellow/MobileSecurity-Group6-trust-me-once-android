# Validation and preserved release — November 16, 2026

Preparation commit: `752bb133d9efe42ce2e32658c4dbd42a121b6e32`.
[PR #26](https://github.com/AdamSoto-CyberFellow/MobileSecurity-Group6-trust-me-once-android/pull/26).
[Successful validation run 43895837589](https://github.com/AdamSoto-CyberFellow/MobileSecurity-Group6-trust-me-once-android/actions/runs/43895837589), job 133399025253.

## Completed checks

- All 273 retrieved source/evidence text files matched the frozen main Git blob IDs.
- Full clean GitHub checkout: Python helpers compiled.
- SHA-256 validation passed for all 240 files covered by the retained software archive manifest and eight files covered by the phone manifest.
- Twelve matrix case assertions and four priority/control records passed offline consistency checks; four redirection exclusions remain exclusions.
- All sixteen case-index log/initial/result URLs map to entries in the frozen source tree.
- Curated export created: 341 files. Frozen source objects matched their Git hashes and sizes; the ZIP was extracted and all included bytes compared.
- Downloaded artifact and nested release ZIP independently matched their recorded SHA-256 digests. The offline evidence verifier also passed against the extracted export.

These are evidence-integrity and export checks, not a new Android runtime run or independent human sign-off.

## Durable candidate ZIP

[trust-me-once-reviewed-candidate.zip](release/trust-me-once-reviewed-candidate.zip)

SHA-256: `c7745731b315cb5f4aae565a891308716baed7a4dfb8d5ee2044584f474f869e`

The ZIP's Outputs snapshot is preparation commit 752bb133; later validation notes and the ZIP itself are outside that snapshot to avoid recursive packaging. The archive includes RELEASE-PROVENANCE.json and RELEASE-SHA256SUMS. The original manifest-covered evidence bytes are preserved. No Git history, personal archives or unrelated signing credentials are included. The published demo signing keystore and wrapper JAR are intentional required build inputs.

The original workflow download artifact expires February 14, 2027. This committed ZIP and its underlying source/evidence do not depend on that download.

## Remaining checks

- HTML visual rendering could not be verified locally because the available Chromium process could not launch in this execution environment. The HTML is static and its evidence links were checked against the source inventory; visually review it before recording.
- Android build/runtime was not newly rerun for these documentation/output changes. The measured source/environment remains the historical November 11 run.
- Human recording/audio review, independent teammate runtime sign-off, actual shared-document integration, scope/access decision and teammate acceptance remain pending.
