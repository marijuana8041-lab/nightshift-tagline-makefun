#!/usr/bin/env python3
"""The Nightshift Tagline Contest.

Writes one tagline (<=100 chars, under fifteen words) to /output/entry.txt.
Eleven words. It names what Nightshift measures (every x402 payment,
on-chain), makes a concrete claim, and carries the honesty angle of
published corrections. Short enough to remember, specific enough to trust.
A tagline a working crypto developer would repeat back.
"""

import os

LINE = (
    "Nightshift counts every x402 payment on-chain \u2014 real numbers, "
    "corrections included."
)


def main():
    # Gate: /output/entry.txt must be 1-100 chars of UTF-8 text.
    assert 1 <= len(LINE) <= 100, f"line is {len(LINE)} chars, must be 1-100"
    assert len(LINE.split()) < 15, "tagline must be under fifteen words"
    assert LINE.strip() == LINE, "line must not start or end with whitespace"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)}-char entry to {out_path}:")
    print(LINE)


if __name__ == "__main__":
    main()
