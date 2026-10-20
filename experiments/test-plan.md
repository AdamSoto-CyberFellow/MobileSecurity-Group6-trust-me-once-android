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

## Core software matrix (16 cases)

| Attack vector | customScheme | unverifiedWeb | verifiedLinks | hardenedLinks |
|---|---|---|---|---|
| Interception / competing-handler routing | Not run | Not run | Not run | Not run |
| Unauthenticated access | Not run | Not run | Not run | Not run |
| Parameter tampering | Not run | Not run | Not run | Not run |
| Intent redirection | Not run | Not run | Not run | Not run |

Physical NFC injection (4 cases) is tracked separately under issue #6.

## Expected behavior (hypotheses to confirm, not results)

These are predictions from the design; they become results only once run and
evidenced.

- **Interception:** EvilDemo can receive the link under `customScheme` and
  `unverifiedWeb`; App Links verification should route `verifiedLinks` and
  `hardenedLinks` to BankDemo exclusively.
- **Unauthenticated access:** the first three flavors execute a logged-out
  transfer; `hardenedLinks` blocks with `reason=not_authenticated`.
- **Parameter tampering:** the first three flavors act on the tampered amount;
  `hardenedLinks` blocks with `reason=bad_signature`.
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
