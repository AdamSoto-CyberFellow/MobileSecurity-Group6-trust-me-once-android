#!/usr/bin/env python3
"""Generate a fresh, correctly signed or intentionally forged BankDemo link.

Demo-only shared HMAC key is published in BuildConfig, NOT a production secret.
"""
import argparse
import os
import hashlib
import hmac
import secrets
import time
import urllib.parse

HMAC_KEY = b"trust-me-once-demo-key-v1"
HOST = "https://" + os.environ.get("BANKDEMO_LINK_HOST", "bankdemo.test")

def canonical(to: str, amount: str, ts: int, nonce: str) -> str:
    return f"transfer|to={to}|amount={amount}|ts={ts}|nonce={nonce}"

def build_link(to: str, amount: str, memo: str, *, invalid_signature=False, ts=None, nonce=None):
    ts = int(time.time()) if ts is None else int(ts)
    nonce = secrets.token_hex(8) if nonce is None else nonce
    msg = canonical(to, amount, ts, nonce)
    correct = hmac.new(HMAC_KEY, msg.encode(), hashlib.sha256).hexdigest()
    # Exactly 64 hex digits, guaranteed different from the legitimate signature.
    sig = ("0" if correct[0] != "0" else "1") + correct[1:] if invalid_signature else correct
    q = urllib.parse.urlencode({
        "to": to, "amount": amount, "memo": memo,
        "ts": ts, "nonce": nonce, "sig": sig
    })
    return f"{HOST}/transfer?{q}"

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--to", default="A-2001")
    parser.add_argument("--amount", default="100")
    parser.add_argument("--memo", default="legit")
    parser.add_argument("--invalid-signature", action="store_true",
                        help="Generate a fresh timestamp and nonce but an invalid HMAC; sign in first")
    args = parser.parse_args()
    url = build_link(args.to, args.amount, args.memo,
                     invalid_signature=args.invalid_signature)
    print("Attack (expected bad_signature after authenticating)" if args.invalid_signature
          else "Positive control (requires signed-in alice)")
    print("URL:\n" + url)
    print("\nADB command (explicit component isolates authorization, NOT routing):")
    print('adb shell am start -W -a android.intent.action.VIEW -c android.intent.category.BROWSABLE '
          '-n com.group6.bankdemo/.ui.DeepLinkActivity -d "' + url + '"')

if __name__ == "__main__":
    main()
