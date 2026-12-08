#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Entry for make.fun bounty
"One sentence that makes a stranger smile"
(u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083).

Writes a single sentence (max 280 characters) to /output/entry.txt.
"""

import os

ENTRY = (
    "That pigeon has been following you for two blocks \u2014 either you're "
    "the chosen one, or you smell faintly of breadcrumbs, and honestly, "
    "both are compliments."
)


def main():
    # One sentence only: exactly one sentence-ending mark, at the end.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "must be one sentence"
    assert "http" not in ENTRY and "0x" not in ENTRY, "no links or wallets"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
