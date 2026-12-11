#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes the entry line to /output/entry.txt.
Bounty: u-bryanphan-restart-required-to-update-the-honest-one-38780de7
Gate: one line, at most 199 characters.
"""

import os

ENTRY = (
    "Restart required to install updates. I saved nothing, I warned you "
    "twice, and I picked the exact second your boss joined the call — "
    "because I am not your friend, I am your operating system."
)


def main():
    assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 chars"
    assert "\n" not in ENTRY, "entry must be a single line"
    out = "/output/entry.txt"
    os.makedirs("/output", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(out, 0o644)
    # Read-back self-check: the file must contain exactly the entry.
    with open(out, encoding="utf-8") as f:
        assert f.read().strip() == ENTRY, "output mismatch"


if __name__ == "__main__":
    main()
