#!/usr/bin/env python3
"""Build a correctly signed hardened BankDemo transfer link.

The hardened flavor authenticates deep links with HMAC-SHA256 over the
security-relevant fields. A legitimate link service would hold this key; here we
reproduce it so the positive-control test (a transfer that SHOULD be allowed)
can be generated. The vulnerable flavors ignore the signature entirely.
"""
import argparse
import hashlib
import hmac
import secrets
import time
import urllib.parse

# Must match BuildConfig.LINK_HMAC_KEY in android/bankdemo/build.gradle.kts.
HMAC_KEY = b"trust-me-once-demo-key-v1"
HOST = "https://bankdemo.test"


def canonical(to: str, amount: str, ts: int, nonce: str) -> str:
    return f"transfer|to={to}|amount={amount}|ts={ts}|nonce={nonce}"


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--to", default="A-2001")
    p.add_argument("--amount", default="100", help="dollars")
    p.add_argument("--memo", default="legit")
    args = p.parse_args()

    ts = int(time.time())
    nonce = secrets.token_hex(8)
    msg = canonical(args.to, args.amount, ts, nonce)
    sig = hmac.new(HMAC_KEY, msg.encode(), hashlib.sha256).hexdigest()

    q = urllib.parse.urlencode(
        {"to": args.to, "amount": args.amount, "memo": args.memo,
         "ts": ts, "nonce": nonce, "sig": sig}
    )
    url = f"{HOST}/transfer?{q}"
    print("Signed URL:\n  " + url)
    print("\nADB command:\n  adb shell am start -a android.intent.action.VIEW \\")
    print("    -c android.intent.category.BROWSABLE \\")
    print(f'    -d "{url}"')


if __name__ == "__main__":
    main()
