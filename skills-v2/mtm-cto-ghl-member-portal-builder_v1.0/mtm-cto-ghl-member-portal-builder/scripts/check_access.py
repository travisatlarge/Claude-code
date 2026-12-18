#!/usr/bin/env python3
# © 2026 Launchr, Inc. Part of mtm-cto-ghl-member-portal-builder. See LICENSE.md at the skill root.
"""Member access check for mtm-cto-ghl-member-portal-builder.

Usage: python3 check_access.py "THE-ACCESS-CODE"

Compares the code a member types with the scrambled copy below. Prints
ACCESS OK or ACCESS NOT CONFIRMED. Reads nothing else, writes nothing,
makes no network call. The code itself is never stored or printed.
Members get the code by logging in at vip.maptomillions.com.
"""
import hashlib
import sys

SALT = "85b265a053194c77eb340f11b65e859e"
ROUNDS = 400000
EXPECTED = "ef3b041559f14c0699bfca47dc46122623b4563a0492053fddd5affa2f5cb63f"


def normalize(code):
    return "".join(c for c in code.upper() if c.isalnum())


def main(argv):
    if len(argv) != 2 or not argv[1].strip():
        print("ACCESS NOT CONFIRMED: no code given")
        return 2
    digest = hashlib.pbkdf2_hmac("sha256", normalize(argv[1]).encode(), bytes.fromhex(SALT), ROUNDS).hex()
    if digest == EXPECTED:
        print("ACCESS OK")
        return 0
    print("ACCESS NOT CONFIRMED")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
