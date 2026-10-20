#!/usr/bin/env bash
# Regenerate assetlinks.json from the committed shared debug keystore.
# Run this only if the keystore is ever rotated. The fingerprint it prints must
# match the one in .well-known/assetlinks.json.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
keystore="$here/../android/app-signing/bankdemo-shared-debug.keystore"
fp="$(keytool -list -v -keystore "$keystore" -storepass bankdemo -alias bankdemo-debug \
  | awk -F'SHA256: ' '/SHA256:/{print $2; exit}' | tr -d ' ')"
echo "Signing SHA-256: $fp"
cat > "$here/.well-known/assetlinks.json" <<JSON
[
  {
    "relation": [
      "delegate_permission/common.handle_all_urls"
    ],
    "target": {
      "namespace": "android_app",
      "package_name": "com.group6.bankdemo",
      "sha256_cert_fingerprints": [
        "$fp"
      ]
    }
  }
]
JSON
echo "Wrote $here/.well-known/assetlinks.json"
