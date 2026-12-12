#!/usr/bin/env python3
"""Two-Factor Authenticator - generate TOTP codes (RFC 6238) with stdlib only."""
import argparse
import base64
import hashlib
import hmac
import secrets
import struct
import sys
import time

def generate_secret():
    return base64.b32encode(secrets.token_bytes(20)).decode().rstrip("=")

def totp(secret, timestamp=None, digits=6, period=30):
    timestamp = int(time.time()) if timestamp is None else timestamp
    key = base64.b32decode(secret.upper() + "=" * (-len(secret) % 8))
    counter = int(timestamp // period)
    msg = struct.pack(">Q", counter)
    digest = hmac.new(key, msg, hashlib.sha1).digest()
    offset = digest[-1] & 0x0F
    code = (struct.unpack(">I", digest[offset:offset + 4])[0] & 0x7FFFFFFF) % (10 ** digits)
    return str(code).zfill(digits)

def verify(secret, code, window=1):
    now = int(time.time())
    for step in range(-window, window + 1):
        if totp(secret, now + step * 30) == code.strip():
            return True
    return False

def main():
    p = argparse.ArgumentParser(description="Generate and verify TOTP 2FA codes.")
    p.add_argument("--secret", help="Base32 TOTP secret")
    p.add_argument("--generate-secret", action="store_true", help="Create a new random secret")
    p.add_argument("--verify", help="Verify a 6-digit code against --secret")
    a = p.parse_args()
    if a.generate_secret:
        secret = generate_secret()
        print("New secret (keep it safe, add to your authenticator app): %s" % secret)
        print("Current code: %s" % totp(secret))
        return 0
    if not a.secret:
        p.error("provide --secret, or use --generate-secret")
    if a.verify:
        print("VALID" if verify(a.secret, a.verify) else "INVALID")
        return 0 if verify(a.secret, a.verify) else 1
    code = totp(a.secret)
    remaining = 30 - (int(time.time()) % 30)
    print("Current code: %s (valid for %d more seconds)" % (code, remaining))
    return 0

if __name__ == "__main__":
    sys.exit(main())
