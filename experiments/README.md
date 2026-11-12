# Experiments — Results & Evidence

Single source of truth for every attack run in this project. If a result is not
in `results.csv` with matching proof in `evidence/`, it did not happen.

- **Raw data:** `results.csv` — one row per run
- **Proof:** `evidence/` — logs + screenshots, one set per run (see `evidence/README.md`)
- **Summary view:** the matrix below

Owner: Ashley (@ans711-tech). Runs are handed over by Adam / Isha — recorded here as
reported, never invented. If a row is ambiguous, ask the person who ran it first.

## Results matrix

Flavors across the top, the five attack vectors down the side.
Cells start as "Not run" and change only when a valid run with saved evidence exists.

| Attack vector | customScheme | unverifiedWeb | verifiedLinks | hardenedLinks |
|---|---|---|---|---|
| Interception / competing-handler routing | Not run | Not run | Not run | Not run |
| Unauthenticated access | Vulnerable [a] | Not run | Vulnerable [c] | Resistant [a] |
| Parameter tampering | Not run | Not run | Not run | Resistant [a][b] |
| Intent redirection | Not run | Not run | Not run | Not run |
| Physical NFC injection | Not run | Not run | Vulnerable [c] | Not run |

**Notes:**
- **[a]** Results from the API 33 CI run of 2026-10-27 (source commit `b6d801f`). These
  cases target `com.group6.bankdemo/.ui.DeepLinkActivity` explicitly, so they test
  **application-layer authorization**, not Android App Links routing/interception.
- **[b]** INTEG-01 tested a forged HMAC signature (tampering with the link's integrity
  envelope); the hardened app rejected it with `reason=bad_signature`.
- **[c]** The reviewed physical-phone comparison of 2026-11-11 used only
  `verifiedLinks`. Both the Flipper NFC run and the EvilDemo software control
  started signed out and show the simulated $5,000 transfer executing, with
  A-1001 ending at $0. See the [comparison and proof](../docs/nfc-comparison-2026-11-11/README.md).
  Device/OS versions and the physical interaction are operator-reported.
  The captured NFC notice is separate from the direct app opening, not an
  "Open link" prompt. No hardened physical case or broader routing claim follows.

> **Verification scope:** the earlier default-host emulator run recorded
> `bankdemo.test: legacy_failure`. The new phone runs use the public host,
> but no phone `pm get-app-links` output was collected; its domain state is
> **not measured**. The `verifiedLinks` build label is not OS-verification
> evidence. These protected-action results do not change routing/interception
> cells, which remain "Not run".

### Legend

- **Vulnerable** — the attack caused unintended routing or an unauthorized privileged action, shown by evidence.
- **Resistant** — the attack was delivered but failed to cause the prohibited behavior, shown by evidence (e.g. a logged `DECISION=BLOCK` with no action executed).
- **Not run** — no valid run yet, OR the case was blocked by a setup/infrastructure failure. Gets **no** security conclusion. Record any operational failure in the row's observed-action and evidence fields, not as a security outcome.

> Opening an activity alone is **not** a bypass. A cell only leaves "Not run" when the
> evidence shows protected data accessed, the protected action executed, or the attack
> delivered and denied.

## results.csv columns

One row per run, in this order:

`case_id`, `run_id`, `attack_vector`, `flavor`, `source_commit`, `emulator`,
`initial_auth_state`, `verification_state`, `payload`, `delivery_method`,
`expected_safe_behavior`, `receiving_app`, `receiving_activity`,
`observed_action_or_state`, `security_outcome`, `evidence_path`, `repro_steps`

The historical `emulator` column also records physical-phone environments;
its header is unchanged. For the phone comparison, the receiver is the
visible app label, and the unmeasured activity/domain fields are explicit.

A positive functional control (e.g. POS-01, a legitimate signed transfer that is
allowed) is recorded in `results.csv` to confirm the controls don't break normal use,
but it is not an attack case and does not occupy a matrix cell.

## How a run gets recorded

1. Adam or Isha hands over the Logcat capture(s) + screenshot for a run.
2. Save the evidence into `evidence/` using the naming rule (see `evidence/README.md`).
3. Add one row to `results.csv` with every field filled in, pointing `evidence_path`
   at that run's evidence folder.
4. Update the matching cell in the matrix above (or add a note for a non-attack control).
5. If anything is unclear, ask the person who ran it before recording it.
