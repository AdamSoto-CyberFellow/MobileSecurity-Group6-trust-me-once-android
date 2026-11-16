# Seven-minute software demonstration

Target length: approximately seven minutes with deliberate evidence pauses. Rehearse at about 130 spoken words per minute and adjust pauses to the recording. Read narration in your own voice. This file is not a completed recorded clip.

Keep this label visible throughout: **Historical runtime evidence • November 11, 2026 • Run 43107646565 • API 33 • not a new live test**.

Open `evidence-viewer.html` locally. It presents actual archived log excerpts with links to the original files. Use the index to open initial/post-action screenshots beside logs when recording. Do not redraw an app screen or run expired signed payloads and describe the result as the original test.

## 0:00–0:45 | Question and environment

Show: source freeze, historical run URL and API 33 environment; then the four-flavor comparison.

“Our project asks whether Android's verification of a deep-link destination also protects the action requested by that link. We built BankDemo and EvilDemo using simulated accounts and transfers. The four BankDemo configurations share the same basic app behavior while changing routing and application controls. I am walking through retained runtime evidence from November eleventh, not presenting a new live test. The tested source is 0ec4924, on a fresh Pixel 2 profile running Android thirteen, API thirty-three, in Ubuntu twenty-four-oh-four GitHub Actions. The current repository also includes later evidence and harness maintenance, so we retain the original tested source separately.”

Pause on the run and source identifiers.

## 0:45–1:35 | Contestable custom-scheme routing

Show: ROUTE-customScheme command, delivery chooser screenshot, selection and EvilDemo capture Logcat.

“First, who receives a bankdemo link? This is an implicit VIEW intent. The command does not force EvilDemo as its destination. Android displayed competing handlers, and the test selected EvilDemo through the visible chooser. EvilDemo then logged the captured URI. This shows contestable ownership of the custom scheme and chooser-mediated capture. It does not show silent automatic hijacking. Routing and authorization are different questions, so we next address BankDemo explicitly to test what the app does when the request reaches it. That explicit delivery deliberately removes the chooser from the authorization experiment.”

Pause on exact payload equality in the EvilDemo log.

## 1:35–2:25 | Signed-out vulnerable transfer

Show: UAUTH-customScheme initial UI, explicit command, decision/action lines and post-action screenshot.

“Here is BankDemo's initial signed-out state. The fake source account begins with five thousand dollars. We deliver a request to transfer five thousand dollars to A-2001. The vulnerable configuration allows it without application-layer checks. The action log specifically records EXECUTED and LOGGED_OUT, and the resulting UI shows a zero-dollar A-1001 balance. Opening a screen would not prove this finding. The decision, execution log and visible balance change together establish the prohibited action. The unverified-web and verified-only configurations also executed the equivalent explicitly delivered signed-out request in the software matrix.”

Pause on initial state and final balance.

## 2:25–3:30 | Verified delivery still executes

Show: ROUTE-verifiedLinks verification state, implicit command, initial UI, action log and final UI.

“The most useful comparison is the verified-only build. The archived Android package-manager output says the public domain is verified. We use adamsoto-cyberfellow dot github dot io, not the historical bankdemo dot test host whose verification failed. With EvilDemo installed, an implicit HTTPS request resolved to BankDemo's DeepLinkActivity. Domain ownership worked in this trial. Yet the app was signed out, and it still executed the five-thousand-dollar transfer. The same trial can resist attacker interception and remain vulnerable to transaction authorization. That is our central finding: choosing the intended receiver does not establish permission to execute the requested action. The physical phone's verification state was not measured and is not inferred from this emulator.”

Pause on verified state, receiver and LOGGED_OUT execution together.

## 3:30–4:15 | Hardened authentication rejection

Show: UAUTH-hardenedLinks initial UI, command, `not_authenticated` and blocked result.

“Now we add the application guard. Starting signed out, the equivalent request reaches BankDemo but is rejected with not_authenticated. There is no executed transfer in the captured log, and the UI says the request was rejected before touching a balance. This explicit matrix delivery tests authorization. Separately, the hardened implicit routing trial also had a verified public domain and reached BankDemo. We do not substitute an explicit component launch for proof of OS routing.”

Pause on the lack of an execution entry and the blocked UI.

## 4:15–5:15 | Signed amount tampering and forged signature

Show: TAMP-hardenedLinks original signed URI versus delivered URI, signed-in initial UI, `bad_signature`; then INTEG-01.

“Authentication alone is insufficient when a request's parameters can change. After signing in as alice, we generated a fresh signed one-hundred-dollar request and changed only the amount to two hundred dollars. The original timestamp, nonce and signature remained. Both amounts fit the starting balance, so insufficient funds cannot explain rejection. The vulnerable builds executed the altered amount and ended at forty-eight hundred dollars. HardenedLinks rejected it with bad_signature and no execution. A separate priority control used an intentionally forged signature and was also rejected after sign-in. The published HMAC key is demonstration material; a key embedded in an app does not establish production sender authentication. These observations concern the exact fields and conditions tested.”

Pause on the amount-only difference and unchanged signature.

## 5:15–6:10 | Legitimate positive control

Show: POS-01 metadata, signed-in valid request, ALLOW/EXECUTED lines, $4,900 UI.

“A defense that blocks every request would not preserve the app's purpose. Our positive control starts signed in and supplies a fresh, correctly signed one-hundred-dollar transfer. The guard allows authenticated, validated, authorized and signed input; the action executes and A-1001 ends at forty-nine hundred dollars. This is a legitimate functional control, not an additional attack-matrix cell. The older priority harness retains metadata and final UI but not the matrix harness's initial screenshot. We preserve that evidence limitation rather than implying every run has identical proof.”

Pause on allowed decision, executed amount and resulting balance.

## 6:10–7:00 | Boundaries and handoff

Show: matrix and scope counts; end on the two decisions.

“We evaluated twelve applicable software cells and four priority/control runs. Four intent-redirection cells are excluded because the app has no forwarding sink. Excluded does not mean resistant. The unverified HTTPS routing case reached Chrome's first-run activity; we do not claim completed browser navigation. Custom-scheme capture required the chooser selection. Each matrix condition ran once, so these are bounded synthetic-testbed observations. Isha's separate NFC comparison covers one vulnerable flavor and does not establish hardened NFC protection. Independent human teammate runtime sign-off remains its own gate. The practical takeaway is to verify link routing and also authenticate, validate and authorize the requested action at the app boundary.”

## Recording and handoff checklist

- Record at readable resolution with microphone audio; hide unrelated tabs, notifications and personal data.
- Keep the historical-evidence label and source/run identifier visible. Retain captions when useful.
- Show real initial/result captures from the index and raw decision/action logs; do not animate invented app actions.
- Review the complete clip for audible narration, seven-minute pacing and correct evidence labels.
- Save the final clip in `Outputs/recordings/software-demo.mp4` or retain a durable approved course link with SHA-256, duration and reviewer acknowledgment in `Outputs/recordings/README.md`.
- Isha records actual hardware interaction separately; no physical scan is reconstructed here.
- Final clip URL/hash and human review are pending. Do not close #22 until those exist.
