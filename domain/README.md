# Domain association: `bankdemo.test`

Android App Links verification only succeeds when the OS can fetch a Digital
Asset Links file over **HTTPS** from the exact host the app claims, and that file
names the app's package and signing-certificate SHA-256 fingerprint.

This folder holds that file and the instructions to serve it to the API 33
emulator.

## What is committed

```
domain/
├── .well-known/
│   └── assetlinks.json        # package + signing fingerprint for BankDemo
├── generate-assetlinks.sh     # regenerates the file if the keystore rotates
└── README.md
```

`assetlinks.json` is already filled in for:

- **Package:** `com.group6.bankdemo`
- **Signing cert SHA-256:** matches `android/app-signing/bankdemo-shared-debug.keystore`

Because every teammate builds with that one committed keystore, the fingerprint
is identical on every machine, so this single file verifies for everyone.

## The host is `bankdemo.test`, not a public domain

`.test` is a reserved TLD that never resolves on the public internet, so we serve
it locally and point the emulator at our local HTTPS server. Android App Links
verification requires HTTPS with a certificate the device trusts.

## Serving it to the emulator (outline)

The exact, validated steps belong in this file once Ashley's HTTPS work (issue
#4) is done. The approach:

1. Stand up a local HTTPS server that serves
   `https://bankdemo.test/.well-known/assetlinks.json` from this folder.
2. Make the emulator resolve `bankdemo.test` to that server and trust its CA
   (install the CA via `adb` into the user trust store, or use a dev CA the
   image already trusts).
3. Trigger verification and confirm it independently:

   ```bash
   # Ask the OS to (re)verify the installed BankDemo build.
   adb shell pm verify-app-links --re-verify com.group6.bankdemo
   adb shell pm get-app-links com.group6.bankdemo
   ```

   The `verifiedLinks` / `hardenedLinks` builds should report the domain as
   `verified`. Manually choosing BankDemo as the handler is **not** verification
   and must not be recorded as such.

## If the fingerprint ever changes

Rerun:

```bash
bash domain/generate-assetlinks.sh
```

and re-serve the updated file.
