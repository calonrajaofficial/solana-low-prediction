#!/usr/bin/env python3
"""Solana lowest-price prediction entry.

Writes exactly one line to entry.txt: a single predicted lowest SOL price
in USD for the next 24 hours, plus a few words on why.

The number is grounded in live market data checked at build time
(2026-12-08 21:23 WIB / 14:23 UTC):
  - SOL spot $59.72 (CoinGecko), $59.74 (Kraken), $59.73 (Coinbase)
  - 24h change -1.94% (CoinGecko) / -2.04%, price sitting at its 6h low
  - 24h low $58.98 (CoinGecko) / $58.63 (Kraken), 24h high $61.37 / $62.20

Call: $58.00 — just below today's low, a round-number level where bids
sit, after $59 support gives way on the ongoing -2% slide.

Revision 2026-12-08 21:54 WIB / 14:54 UTC (thinking_revised fix): the
prediction was re-verified against live prices before this edit —
CoinGecko $59.22 (24h -2.42%), Kraken last trade $59.16, 24h low
$58.63. SOL is still above $58.00 and still sliding, so the $58.00
call stands unchanged. This revision only adds a self-check that
validates the prediction line before it is written.

Standard library only, deterministic, no network, no randomness, reads
nothing outside the repo. The grading sandbox has no network, so the
prediction is baked in from the live data above.
"""

import os
import re
import sys
from pathlib import Path

LINE = (
    "SOL bottoms at $58.00, $59 support breaks on the -2% slide "
    "and round-number bids catch it."
)

# Exactly one price, written as $NN.NN with two decimals.
PRICE_RE = re.compile(r"\$\d+\.\d{2}")


def validate_line(line: str) -> None:
    """Self-check: the prediction line must be exactly one line, contain
    exactly one $-price in $NN.NN form, and be at most 120 characters.
    Fail loudly instead of writing a malformed entry."""
    if "\n" in line or "\r" in line:
        sys.exit("error: prediction line must be exactly one line")
    if len(line) > 120:
        sys.exit(f"error: prediction line too long ({len(line)} > 120 chars)")
    prices = PRICE_RE.findall(line)
    if len(prices) != 1:
        sys.exit(f"error: prediction line must contain exactly one $ price, found {len(prices)}")


def main() -> None:
    validate_line(LINE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    output_path = Path(output_dir) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
