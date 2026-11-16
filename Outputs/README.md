# Presentation and submission outputs

Prepared November 16, 2026 from main `b928dabdbd3d99d290094747e06022e9e091f1af`.

The presentation's central finding is: **verified routing does not authorize a transfer**. The verified-only build received an implicitly routed link and executed a signed-out simulated transfer; the hardened build rejected it.

| File | Use |
|---|---|
| [Scope and report corrections](scope-and-report-corrections.md) | Consistent scope language and ready-to-integrate replacement paragraphs |
| [Seven-minute demo script](software-demo-script.md) | Timed narration and exact historical evidence to show |
| [Evidence viewer](evidence-viewer.html) | Open locally in a browser; readable historical log excerpts and source links |
| [Presentation plan](presentation-plan.md) | Suggested 22-minute full-team sequence and speaker handoffs |
| [Evidence index](evidence-index.csv) | Machine-readable case-to-proof mapping |
| [Reproduction and release](reproduction-and-release.md) | Browser/cloud and Java 17 routes, source freeze, privacy review |
| [Independent verification form](independent-verification.md) | Teammate's personal evidence inspection and runtime attestation |
| [Issue closeout status](issue-status.md) | Completed preparation versus remaining acceptance gates |
| [Source inventory](source-inventory.json) | Frozen main Git object IDs and file sizes |
| [Offline verifier](verify-evidence.py) | Check retained evidence hashes and case assertions without Android |
| [Release packager](package-release.py) | Create an explicit, reviewed source/evidence ZIP without Git history |

Run from the repository root:

```sh
python3 Outputs/verify-evidence.py
python3 Outputs/package-release.py --destination work/submission-release
```

This package reuses measured November 11 evidence; it does not claim a new emulator or phone experiment. A recorded human narration, independent teammate runtime sign-off, shared-document integration and team/instructor decisions remain pending where noted. No hours, approvals or teammate attestations are manufactured. Adam will prepare the AI-use write-up separately.
