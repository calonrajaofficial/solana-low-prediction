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

Standard library only, deterministic, no network, no randomness, reads
nothing outside the repo. The grading sandbox has no network, so the
prediction is baked in from the live data above.
"""

import os
from pathlib import Path

LINE = (
    "SOL bottoms at $58.00, $59 support breaks on the -2% slide "
    "and round-number bids catch it."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    output_path = Path(output_dir) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
