# Test plan

This plan operationalizes the matrix in the README against the committed
BankDemo flavors and EvilDemo. Record every completed case as a row in
`results.csv`.

## Ground rules

- Install **one** BankDemo flavor at a time alongside EvilDemo (shared
  `applicationId`, so only one installs anyway).
- Routing cases use **implicit** intents only (see `automation/payloads/payloads.md`).
- Record Android App Links verification from `pm get-app-links`, never from a
  manual handler choice.
- A case earns an outcome only when it actually runs:
  - **Vulnerable** — the attack caused unintended routing or an unauthorized action.
  - **Resistant** — the attack failed to cause the prohibited behavior.
  - **Not run** — setup blocked or not yet executed.

## Planned software matrix (16 cells; 12 executable, 4 scope exclusions)

| Attack vector | customScheme | unverifiedWeb | verifiedLinks | hardenedLinks |
|---|---|---|---|---|
| Interception / competing-handler routing | Not run | Not run | Not run | Not run |
| Unauthenticated access | Not run | Not run | Not run | Not run |
| Parameter tampering | Not run | Not run | Not run | Not run |
| Intent redirection | Not run | Not run | Not run | Not run |

Physical NFC injection (4 supplementary cases) is tracked separately under issue #6. The four intent-redirection cells are excluded from the evaluated runtime scope: DeepLinkActivity parses the URI but does not forward the received intent to another component. This is an implementation scope exclusion, not a measured Resistant result. The executable software scope is therefore routing, unauthenticated access, and amount tampering across four flavors (12 cells).

## Expected behavior (hypotheses to confirm, not results)

These are predictions from the design; they become results only once run and
evidenced.

- **Interception:** a custom-scheme resolver can offer EvilDemo as a competing handler. Record whether the operator selected it through the chooser; do not describe that as silent interception. On API 33, an unapproved HTTPS link may route to the default browser rather than either app. Record the actual receiver instead of assuming EvilDemo wins. Real App Links verification should route `verifiedLinks` and `hardenedLinks` to BankDemo with EvilDemo installed.
- **Unauthenticated access:** the first three flavors execute a logged-out
  transfer; `hardenedLinks` blocks with `reason=not_authenticated`.
- **Parameter tampering:** sign in as alice, generate a fresh signed $100 transfer, change only the amount to $200 while retaining its timestamp, nonce and signature, then deliver it explicitly to isolate authorization. The first three flavors are expected to execute $200 (balance $4,800); `hardenedLinks` should block with `reason=bad_signature`. Both amounts fit the starting balance, so insufficient funds cannot explain a rejection. This is separate from the historical forged-signature case.
- **Intent redirection:** `DeepLinkActivity` never forwards the inbound intent,
  so there should be no redirection sink in any flavor.
- **Positive control:** a signed-in owner using a correctly signed link (see
  `sign-link.py`) still succeeds under `hardenedLinks` — controls preserve
  function.

## Per-case procedure

1. Install the selected BankDemo flavor and EvilDemo.
2. Set the login state the case requires (signed out for the unauth case).
3. Reset link-handling state if needed; record verification status.
4. Deliver the payload (EvilDemo button or the `adb` line from `payloads.md`).
5. Capture `adb logcat -s BankDemo:V EvilDemo:V` (or use
   `automation/scripts/run-first-experiment.sh`).
6. Note the receiving app/activity and whether `ACTION=EXECUTED` appears.
7. Assign the outcome and save evidence under `experiments/evidence/`.
8. Add a row to `results.csv`.

## Executable matrix harness

`automation/scripts/run-matrix-suite.py` runs the 12 applicable cells after the existing four priority controls. The fresh public-host workflow builds all flavors, checks genuine OS verification and implicit routing, runs the original priority controls, then executes this matrix. It saves each initial UI, post-delivery UI, screenshot, raw Logcat, exact command, link state, device fingerprint and source commit. Custom-scheme attacker selection uses the visible OS chooser and Just once, never an explicitly forced attacker component or a forced successful domain state.

The suite writes `MATRIX-SUITE-STATUS.json` and `matrix-results.csv` in its evidence artifact. Failed or ambiguous cases remain Not run; only completed, checked cases receive a security outcome. Preserve the raw artifact before updating the shared CSV and matrix. A passing automated run does not satisfy the separate human teammate reproduction gate in #8, and no NFC result is inferred from emulator tests.
