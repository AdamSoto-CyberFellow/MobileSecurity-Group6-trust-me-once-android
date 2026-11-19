# Supplementary run 40584208148 (October 27, 2026)

Preserved during branch consolidation (#18, #24). These files were committed by
the CI workflow to the PR #11 head branch after PR #11 was squash merged, so they
never reached `main`. They are copied here byte for byte from branch tip
`37644a8ce66a2685f148af18e7586f22b00048c8`; `SHA256SUMS` covers every file.

| Field | Value |
|---|---|
| Workflow run | [40584208148](https://github.com/AdamSoto-CyberFellow/MobileSecurity-Group6-trust-me-once-android/actions/runs/40584208148) |
| Started (UTC) | 2026-10-27T21:14:34Z |
| Tested source | `2bc6fbe6f739ea571c7e4b91212d91fa4e3defc5` |
| Environment | API 33 x86_64 Google emulator on GitHub Actions |
| Delivery | Explicit BankDemo component intents (application authorization only) |
| Suite status | PASSED |

| Case | Flavor | Observed |
|---|---|---|
| UAUTH-01 | customScheme | Signed-out $5,000 transfer executed; A-1001 balance $0 |
| UAUTH-02 | hardenedLinks | Blocked `not_authenticated`; no balance change |
| INTEG-01 | hardenedLinks | Signed in, forged HMAC blocked `bad_signature` |
| POS-01 | hardenedLinks | Signed in, valid signed $100 transfer executed; balance $4,900 |

## How to use this evidence

- It is a repeat of the four October 27 priority cases, not a new matrix cell and
  not part of the November 11 canonical closeout (`closeout-43107646565`).
- It makes no OS routing or domain-verification claim; `app-links.txt` records
  the historical `bankdemo.test` state.
- `evidence_dir` values inside `assertions.json` and `PRIORITY-SUITE-STATUS.json`
  show the folder names at capture time (repository root of `experiments/evidence/`).
  They were not rewritten, so the hashes still match the original bytes.
- It is CI automation, not independent human runtime verification under #5, #8 or #20.
