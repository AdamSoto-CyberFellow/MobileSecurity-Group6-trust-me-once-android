# Software demo outline

The current recording script, presentation plan and evidence index are in [Outputs](../Outputs/README.md). Use the [seven-minute narration](../Outputs/software-demo-script.md) and [historical evidence viewer](../Outputs/evidence-viewer.html).

Keep a visible label: **Historical runtime evidence, November 11, 2026, run 43107646565, API 33; not a new live test.** The narrated clip is still to be recorded and reviewed under #22.

| Time | Show | Evidence boundary |
|---|---|---|
| 0:00–0:45 | Four flavors, tested source 0ec4924 and environment | Distinguish measured source from later main/preparation commit |
| 0:45–1:35 | Custom-scheme chooser and EvilDemo capture | Implicit routing, visible user-mediated selection; no silent hijack |
| 1:35–2:25 | Signed-out customScheme transfer and $0 result | Explicit BankDemo authorization test; initial state plus ACTION=EXECUTED |
| 2:25–3:30 | Public-host verifiedLinks state and signed-out transfer | Real OS verified state; implicit BankDemo routing still executes unauthorized action |
| 3:30–4:15 | Hardened signed-out rejection | not_authenticated and no executed transfer |
| 4:15–5:15 | Signed-in amount-only tampering and forged signature | bad_signature; sign in first to isolate integrity; published key is demo material |
| 5:15–6:10 | Signed-in valid $100 positive control | ALLOW, EXECUTED, $4,900 balance; legitimate control, not an attack cell |
| 6:10–7:00 | Matrix, limits and handoff | Twelve applicable software cells; four redirection exclusions; one physical NFC flavor |

The unverified HTTPS routing trial reached Chrome FirstRunActivity. Do not stage or claim an observed HTTPS chooser or completed browser navigation. The custom-scheme chooser is a different measured case.

Use adamsoto-cyberfellow.github.io for the public-host results. Historical bankdemo.test verification failed; phone domain verification remains unmeasured. Frida is optional for the reported results. Embedded HMAC and shared signing keys are demonstration material, not production sender authentication.

Isha records the actual physical interaction separately. No hardware recording or independent teammate sign-off is implied by this outline.
