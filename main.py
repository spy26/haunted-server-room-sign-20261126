#!/usr/bin/env python3
"""Funniest Sign on a Haunted Server Room Door — make.fun entry.

Prints the one-line sign (98 characters, single line) for the haunted
server room door. The sign is the entry; the program just delivers it.
"""

SIGN = "Do not enter: the previous admin is still logged in. He died in 2019. His session never timed out."

assert "\n" not in SIGN, "entry must be a single line"
assert len(SIGN) <= 120, f"entry must be at most 120 characters, got {len(SIGN)}"

if __name__ == "__main__":
    line = SIGN.strip()
    assert 1 <= len(line) <= 120, "entry must be 1-120 non-whitespace characters"
    print(SIGN)
