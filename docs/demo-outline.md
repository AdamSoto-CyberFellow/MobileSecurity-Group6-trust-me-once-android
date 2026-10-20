# Demo outline

A tight sequence for the recorded demonstration. It walks the security spectrum
from fully vulnerable to fully hardened using the same logical payload each time,
so the audience sees exactly one variable change at a time.

Keep two Logcat panes open: `adb logcat -s BankDemo:V` and
`adb logcat -s EvilDemo:V`.

## 0. Setup (30s)
- Show the four flavors and EvilDemo. Explain the two decisions: routing vs
  authorization.

## 1. customScheme — routing fails and authorization fails (90s)
- Install `customScheme` + EvilDemo.
- Fire the custom-scheme transfer from EvilDemo (or `payloads.md`).
- Show EvilDemo's `InterceptActivity` can receive `bankdemo://` (routing is
  contestable), and that BankDemo executes a logged-out transfer when it does
  receive it (`ACTION=EXECUTED`, `LOGGED_OUT`).

## 2. unverifiedWeb — HTTPS without verification still contestable (60s)
- Install `unverifiedWeb` + EvilDemo.
- Fire the HTTPS transfer. Show the disambiguation / competing handler: HTTPS
  alone did not establish ownership.

## 3. verifiedLinks — routing fixed, authorization still broken (90s)
- Install `verifiedLinks`. Show `pm get-app-links com.group6.bankdemo` =
  `verified`. EvilDemo can no longer receive the link.
- Now fire the HTTPS transfer so it reaches BankDemo legitimately. It STILL
  executes a logged-out transfer. Key message: verified routing is not
  authorization.

## 4. hardenedLinks — both decisions enforced (120s)
- Install `hardenedLinks`.
- Logged out: fire the transfer → `DECISION=BLOCK reason=not_authenticated`.
- Fire the forged-signature payload → `reason=bad_signature`.
- Fire the tampered amount → `reason=bad_signature`.
- Positive control: sign in, generate a valid link with
  `automation/scripts/sign-link.py`, fire it → `ACTION=EXECUTED`. Controls
  preserve legitimate function.

## 5. Takeaway (30s)
- Routing controls (App Links) stop the wrong app from receiving the link.
- Authorization controls stop the right app from running an unauthorized action.
- You need both. Each alone leaves a complete attack path open.
