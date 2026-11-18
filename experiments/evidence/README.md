# Evidence store

Logs, screenshots, and metadata backing every row in `../results.csv`. Every folder
here maps to a run; every run in the CSV points to a folder here. No dangling
references in either direction.

## Naming rule

```
<case_id>_<run_id>_<flavor>/
```

For example: `UAUTH-01_CI-20261027T210324Z-UAUTH-01_customScheme/`

- `case_id` — the test case (e.g. `UAUTH-01`, `INTEG-01`, `POS-01`)
- `run_id` — unique run identifier (CI runs use a UTC timestamp, e.g.
  `CI-20261027T210324Z-UAUTH-01`)
- `flavor` — `customScheme` | `unverifiedWeb` | `verifiedLinks` | `hardenedLinks`

## What each run folder contains

The CI harness saves a consistent set of files per run:

- `assertions.json` — the automated pass/fail checks for the case
- `logcat.txt` — raw Logcat capture (the `DECISION=` / `ACTION=` lines)
- `metadata.json` — case, run, source commit, emulator, device props, login state
- `intent-command.txt` — the exact command used to deliver the payload
- `app-links.txt` — `pm get-app-links` output at the time of the run
- `post-action-ui.xml` / `post-action-text.txt` — the app's UI state after delivery
- `screenshot.png` — screenshot of the resulting screen

## Physical-phone records

The same case/run/flavor naming rule applies to physical-phone rows.
Their run-folder `README.md` links to the reviewed screenshots and shared
provenance retained in the repository, avoiding duplicate image files.
It records the actual reset/delivery procedure and distinguishes
operator reports from captured UI. If Logcat, domain state or the activity
class was not captured, say so; do not generate substitute raw evidence.
All linked proof files must exist in the same checkout.

## Suite-level file

- `PRIORITY-SUITE-STATUS.json` — machine-generated summary across all cases in a run.

## Recording rule

Keep the `case_id`, `run_id`, and `flavor` in a folder name identical to the matching
row in `../results.csv`, so the two always line up.

## Archived run sets

Folders named `closeout-*`, `reproduction-*`, `infrastructure-*` and
`supplementary-*` are whole-run archives with their own `SHA256SUMS`. The
canonical matrix evidence is `closeout-43107646565/`. `supplementary-40584208148/`
holds a repeat of the October 27 priority cases recovered from the PR #11 head
branch during branch consolidation; see its README. Ashley's independent
compilation record from PR #10 is in `BUILD-VERIFICATION_ashley.md`.
