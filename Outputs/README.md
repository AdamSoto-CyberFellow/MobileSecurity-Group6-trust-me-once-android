# Presentation, evidence, and reproduction

Prepared November 16, 2026 from main `b928dabdbd3d99d290094747e06022e9e091f1af`. Release source refrozen November 18, 2026 at `3269c1a1159754c50fd538c2bb7f230b29ad6889` after branch consolidation and documentation alignment ([branch record](../docs/branch-reconciliation.md)).

**Main finding:** verified routing does not authorize a transfer. Both verified builds opened BankDemo in the routing tests. In separate application-enforcement trials, the verified-only build executed signed-out and altered transfer requests; the hardened build rejected the tested invalid requests and allowed a valid signed-in transfer. Android 13 was unchanged.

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
| [Source inventory](source-inventory.json) | Frozen source Git object IDs and file sizes |
| [Source freezer](freeze-source.py) | Regenerate the inventory for a reviewed commit |
| [Release candidate](release/README.md) | Committed ZIP, digest and content manifest |
| [Offline verifier](verify-evidence.py) | Check retained evidence hashes and case assertions without Android |
| [Release packager](package-release.py) | Create an explicit, reviewed source/evidence ZIP without Git history |

Run from the repository root:

```sh
python3 Outputs/verify-evidence.py
python3 Outputs/package-release.py --destination work/submission-release
```

## Current review status

This repository is public. The final report includes the physical-phone NFC/software comparison and Ashley Samuda's November 28 fresh CI run and independent evidence inspection ([run 46156606376](https://github.com/AdamSoto-CyberFellow/MobileSecurity-Group6-trust-me-once-android/actions/runs/46156606376), [verification record](https://github.com/AdamSoto-CyberFellow/MobileSecurity-Group6-trust-me-once-android/issues/20#issuecomment-7241558435)).

The frozen release ZIP and its manifests are historical snapshots. Their original source commits and validation dates remain unchanged; they do not represent a newly rebuilt package or a new experiment. Planning documents and unsigned forms below should be read in that historical context.

The [presentation video](https://stream.nyu.edu/media/t/1_gznljf7j) and [slides](https://docs.google.com/presentation/d/1yIyxsrqu8SjMS1ZpSxbhTINGg-E4TsPA/edit) are available separately. The recorded video is approximately 27 minutes and still needs trimming to meet the 20–25 minute submission requirement.

This is an educational security testbed with simulated accounts and deliberately vulnerable builds, not banking software for deployment.
