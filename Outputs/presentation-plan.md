# Full-team presentation assembly plan

Target duration: 22 minutes, within the required 20–25 minutes. This is a planning guide; the existing approximately 27-minute recording still needs trimming. Speaker allocations below are a suggested editing structure.

| Time | Segment | Suggested owner | Visual / proof |
|---|---|---|---|
| 0:00–2:00 | Research question and threat model | Isha | External sender, Android resolver, BankDemo guard; simulated funds |
| 2:00–5:00 | Four configurations and method | Ashley | Flavor table; implicit routing versus explicit authorization; scope count |
| 5:00–12:00 | Core software demonstration | Adam | Seven-minute narration and historical evidence viewer |
| 12:00–16:00 | Physical NFC/software comparison | Isha | Real physical interaction recording plus retained phone start/result images |
| 16:00–19:00 | Results and interpretation | Ashley | Canonical matrix with bounded meaning for every outcome |
| 19:00–21:00 | Limits and remediation | Team | HMAC demo key; process-local nonces; no forwarding sink; one trial per cell |
| 21:00–22:00 | Reproduction and takeaway | Team | Source/run provenance, export/access route and two trust decisions |

## Foundations to make explicit

Start with a simple deep-link example. State that Android 13 is unchanged and identify the three configuration layers: link format, app manifest/website association, and BankDemo transfer checks. Explain why each build exists before showing outcomes. Keep routing evidence separate from application-enforcement evidence.

## Slide content to carry into the final deck

1. **Trust Me Once:** Android deep-link routing and application authorization.
2. **Two decisions:** which app receives the link; whether the requested action is permitted.
3. **Controlled comparison:** customScheme, unverifiedWeb, verifiedLinks and hardenedLinks; fake A-1001/A-2001 accounts.
4. **What was measured:** twelve software matrix cells, four priority/control runs, one physical NFC flavor and its software comparison. Four redirection exclusions; three NFC flavors not run.
5. **Method:** implicit VIEW/BROWSABLE routing versus explicit BankDemo authorization; reset, initial UI, command, decision, execution and result.
6. **Historical software evidence:** use the seven-minute segment, including the legitimate control.
7. **NFC delivery:** both recorded verifiedLinks phone deliveries execute the signed-out $5,000 transfer. Phone OS/domain/activity limits must stay visible.
8. **Matrix interpretation:** verifiedLinks received the intended route but still executed unauthorized actions; unverified HTTPS routing is inconclusive because the run stopped at Chrome setup.
9. **Limitations:** synthetic app; one matrix trial; no production prevalence; demo keys; optional Frida; excluded sink absent.
10. **Reproduce and close:** exact source and retained evidence; completed teammate-initiated CI run and independent inspection; public repository access.

## Questions to rehearse

| Question | Evidence-backed response |
|---|---|
| Did App Links fail? | Public-host OS verification worked in the emulator. The verified-only app's authorization was deliberately absent. |
| Why explicitly address BankDemo? | It isolates app authorization; separate implicit cases establish routing. |
| Why not twenty passes? | The original plan included four inapplicable redirection cells and four NFC flavor cells; only one physical flavor was measured. |
| Is the signature production secure? | No. The embedded published key is demonstration material; production trust must be server-enforced with appropriate key management. |
| Is this silent scheme hijacking? | No. The recorded custom-scheme capture was chooser-mediated. |
| What did the unverified web trial show? | Chrome FirstRunActivity received it, with no attacker capture or BankDemo action; completed browser navigation was not established. |
| Did the NFC phone have a verified domain? | Not measured. WEB_VERIFIED is a build label. |
| Did another teammate independently reproduce runtime? | Ashley initiated the November 28 fresh API 33 CI run and independently reviewed its evidence; all four priority controls matched. This was hosted CI, not a local run on her computer. |

## Final assembly acceptance

Keep captions readable, audio consistent and source labels visible. Confirm the report, one-pager and slides use the same approved scope. Link the full raw evidence alongside selected screenshots. Log actual human contributions and hours without converting task estimates into completed effort.
