#!/usr/bin/env python3
"""Call the Bitcoin number — one price call for 00:00 UTC 8 December 2026.

Writes a single sentence (one exact price + one causal reason) to
/output/entry.txt. Stdlib only; no network, no input files.
"""

import os
import re
import sys

ENTRY = (
    "$41,927 — with spot ETF outflows at $1.8 billion over five sessions "
    "and $3.62 billion of liquidations having already flushed the longs, "
    "Monday's redemptions keep draining the bid and Bitcoin slides back "
    "toward the crash low."
)


def self_check(text: str) -> None:
    """Gate mirror: UTF-8, 1-280 chars, one exact $ price, one sentence."""
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 280, f"length {len(text)} outside 1-280"
    assert text.strip(), "entry is whitespace only"
    prices = re.findall(r"\$\d{1,3}(?:,\d{3})+(?!\d)", text)
    assert len(prices) == 1, f"expected exactly one exact $ price, got {prices}"
    # Sentence-terminal periods only: a "." followed by a digit is a decimal
    # point inside "$1.8 billion" / "$3.62 billion", not a sentence end.
    terminals = re.findall(r"\.(?!\d)", text)
    assert len(terminals) == 1 and text.endswith("."), "expected one sentence"
    assert encoded.decode("utf-8") == text


def main() -> int:
    self_check(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
