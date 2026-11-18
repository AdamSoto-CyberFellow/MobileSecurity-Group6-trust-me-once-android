# Branch reconciliation (#18, #24)

Reviewed November 18, 2026 by Adam against `main` at
`f0dfc6af59bd2858e689854bd24390b28c5d333a` (PR #26 merge).

Every non-main branch was compared with `main` file by file. Work that existed
only on a branch was brought into `main` through the consolidation PR before the
branch was deleted. GitHub keeps every pull request's head permanently as
`refs/pull/<n>/head`, so any deleted branch can be restored with:

```sh
git fetch origin pull/<n>/head
git push origin FETCH_HEAD:refs/heads/<name>
```

The one exception is PR #11: its branch tip `37644a8` (a CI evidence commit made
after the squash merge) is one commit past `refs/pull/11/head` (`2bc6fbe`). Every
file that commit added is preserved byte for byte in
`experiments/evidence/supplementary-40584208148/`.

| PR | Outcome | Branch tip | Unique content found | Action |
|---|---|---|---|---|
| #9 | Merged | `cb6b4e8` | None; fully contained in main | Delete branch |
| #10 | Closed without merge | `55e8f3f` | Ashley's `experiments/evidence/BUILD-VERIFICATION_ashley.md` and `domain/VERIFICATION-CHECKS_ashley.md` | Both commits cherry-picked with Ashley's authorship; delete branch |
| #11 | Squash merged | `37644a8` | CI run 40584208148 evidence committed after the squash merge; all other differences are older versions of files main has since replaced | Evidence copied byte for byte to `experiments/evidence/supplementary-40584208148/`; delete branch |
| #12 | Merged | `66ee776` | None | Delete branch |
| #13 | Merged | `4c23179` | None | Delete branch |
| #14 | Merged | `42494f1` | None | Delete branch |
| #15 | Merged | `ce5cc3c` | None | Delete branch |
| #16 | Merged | `acb3038` | None | Delete branch |
| #26 | Merged | `581f072` | None | Delete branch |

## What is not changed

- Merged history on `main` is untouched; nothing is force pushed.
- Ashley's PR #10 record remains her independent **compilation** check at
  `d8b1b84`. It is not runtime verification and does not close #8 or #20.
- The supplementary CI run is a repeat of the four October 27 priority cases.
  It does not change the canonical November 11 matrix (`closeout-43107646565`).
- Repository visibility and reviewer access are unchanged.

## Ongoing convention

Keep `main` as the only long-lived branch. Delete a head branch once its PR is
merged or closed and anything unique on it has been carried into `main`. Any
evidence a workflow writes to a branch after merge should be moved into `main`
before the branch is deleted.

## Reproduction harness fix (PR #28)

While validating this consolidation, the fresh API 33 workflow failed
ROUTE-customScheme twice on a documentation-only change (run 44381300859); the
other 15 cases passed. A diagnostic run showed the OS chooser still in the
foreground after EvilDemo was picked, so the fixed one-second wait missed
EvilDemo's capture screen. PR #28 replaces the wait with a bounded poll; its
run 44390749915 passed all 12 matrix cases and four priority controls. The
failed attempts are infrastructure/harness failures, not security results, and
no historical evidence was changed.
