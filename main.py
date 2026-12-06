#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — make.fun bounty entry.

Writes one original line (1-280 chars) to /output/entry.txt, or to the
path in ENTRY_OUTPUT when set (for local testing).
The line spends the last $100 on one last proper dinner with mum —
groceries, good wine, flowers — because the last money should feed
the person who fed the entrant.
Python 3.13 stdlib only, deterministic, no network, no secrets.
"""

import os

ENTRY = (
    "I'd spend my last $100 on one last proper dinner with my mum: "
    "$60 on groceries, $25 on the good wine she never buys herself, "
    "$15 on flowers for the table \u2014 because if it's the last money "
    "I'll ever have, I want it spent feeding the person who fed me."
)


def main() -> None:
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY.strip() == ENTRY
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
