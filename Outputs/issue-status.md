# Issue review and submission status

## Current status, December 2

The repository is public. Ashley completed a teammate-initiated fresh API 33 CI run and independent inspection on November 28 ([verification](independent-verification.md)). The final report includes the NFC comparison, expanded methodology and interpretation, and team participation. The recorded presentation is approximately 27 minutes and still needs trimming to 20–25 minutes. Final team review and course submission remain pending.

The table and handoff order below are a **historical November preparation record**, not the current status of completed verification or recording. No issues are automatically closed by this documentation update.

## Historical preparation record

Reviewed against main `b928dabdbd3d99d290094747e06022e9e091f1af`, November 16, 2026; updated November 18 after branch consolidation (release source `3269c1a`). Open assigned issues: #5, #8, #18, #22, #24. #8 lists Ashley as primary owner and Adam as backup; it appeared in Adam's assigned filter.

| Issue | Work prepared in this change | Still needed for full closure |
|---|---|---|
| #5 first authorization experiment | Existing measured vulnerable/hardened/control evidence indexed and checked; reproduction consolidated; all retained software and phone manifest hashes passed | Second human teammate personally reproduces and attests |
| #8 build/runtime verification | Existing all-flavor CI build and API 33 evidence reviewed; current Java 17 and public-host instructions supplied | Independent teammate runtime and domain-state evidence; no author self-sign-off |
| #18 final scope | Replacement scope/methodology/results/access paragraphs; README, historical handoff, architecture, payload and NFC kit documents aligned to the evaluated scope | Team/instructor agreement; actual one-pager/shared-draft integration and acknowledgment |
| #22 seven-minute software segment | Timed narration, evidence viewer, shot list and handoff instructions | Record readable, audible narrated segment; review and hand off final clip; Isha records physical interaction |
| #24 reproducible release | Branches reconciled and archived; source refrozen after documentation alignment; Git-object inventory, evidence hashes, offline verifier, export packager, privacy/access checklist; release ZIP rebuilt and checked from a clean clone | Accepted #19/#20 review, team visibility decision, teammate clean build/runtime, reviewer-access confirmation |

No issue is closed merely because these supporting artifacts exist. No new runtime outcomes or completed technical hours are claimed. Automated preparation/checking is not a teammate attestation.

## Handoff order

1. Ashley/independent teammate runs the documented reproduction route and posts their own evidence to #8/#20, then #5 can be accepted.
2. Team confirms scope and access decision in #18; report owner integrates the supplied paragraphs and records the shared revision.
3. Adam records the seven-minute software narration with the historical-evidence label; Isha supplies the separate physical segment.
4. Isha checks results under #19 and verifies the release package/access under #24, then assembles the presentation.

Effort must be logged from actual work performed by each person. Estimates in issues are not completed-hour records.
