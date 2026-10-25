# Experiments — Results & Evidence

Single source of truth for every attack run in this project. If a result is not
in `results.csv` with matching proof in `evidence/`, it did not happen.

- **Raw data:** `results.csv` — one row per run
- **Proof:** `evidence/` — logs + screenshots, one set per run
- **Summary view:** the matrix below

Owner: Ashley (@ans711-tech). Runs are handed over by Adam / Isha — recorded here as
reported, never invented. If a row is ambiguous, ask the person who ran it first.

## Results matrix

Flavors across the top, the five attack vectors down the side.
All cells start as "Not run" and change only when a valid run with saved evidence exists.

| Attack vector | customScheme | unverifiedWeb | verifiedLinks | hardenedLinks |
|---|---|---|---|---|
| Interception / competing-handler routing | Not run | Not run | Not run | Not run |
| Unauthenticated access | Not run | Not run | Not run | Not run |
| Parameter tampering | Not run | Not run | Not run | Not run |
| Intent redirection | Not run | Not run | Not run | Not run |
| Physical NFC injection | Not run | Not run | Not run | Not run |

### Legend

- **Vulnerable** — the attack caused unintended routing or an unauthorized privileged action.
- **Resistant** — the attack failed to cause the prohibited behavior under the documented conditions.
- **Blocked** — the app explicitly refused the action (a logged `DECISION=BLOCK`).
- **Not run** — no valid run yet, or blocked by a setup failure. Gets no security outcome.

> Opening an activity alone is **not** a bypass. A cell only moves off "Not run" when
> the evidence shows protected data accessed, the protected action executed, or the
> action explicitly blocked.

## results.csv columns

One row per run, in this order:

`case_id`, `run_id`, `attack_vector`, `flavor`, `source_commit`, `emulator`,
`initial_auth_state`, `verification_state`, `payload`, `delivery_method`,
`expected_safe_behavior`, `receiving_app`, `receiving_activity`,
`observed_action_or_state`, `security_outcome`, `evidence_path`, `repro_steps`

## How a run gets recorded

1. Adam or Isha hands over the Logcat capture(s) + screenshot for a run.
2. Save the evidence into `evidence/` using the naming rule (see `evidence/README.md`).
3. Add one row to `results.csv` with every field filled in; point
