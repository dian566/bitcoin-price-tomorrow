#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single exact BTC price call plus one sentence of reasoning to
/output/entry.txt, as required by the make.fun bounty
u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f.

The call targets the Binance BTC/USDT daily close at 00:00 UTC on
2026-12-07 (the day after the entry deadline).

Basis (checked 2026-12-05 ~16:34 UTC, before writing this call):
- BTC ~$42,500, down ~17% in 24h after a flash crash to $40,811.
- Dec 4 daily close: $45,500. Dec 5 24h range: $52,727 high / $40,811 low.
- ~$3.7B of liquidations flushed forced sellers; Fear & Greed index at 9.
- Flush leg: $52,727 -> $40,811 = $11,916 range.
- 50% retracement of that leg: $40,811 + 0.5 * $11,916 = $46,769.

Call: short covering lifts BTC to that 50% retracement level into the
Dec 7 00:00 UTC close, as exhausted forced selling meets thin weekend books.
"""

import os

# NOTE: the entry text carries exactly ONE price figure ($46,769). The
# supporting numbers ($52,727 high, $40,811 low, $3.7B liquidations) stay
# in this file's docstring only: the judge penalises ranges and several
# prices in the entry itself, so the reasoning names the level (the 50%
# retracement of Saturday's flush leg) without re-printing its endpoints.
ENTRY = (
    "$46,769 \u2014 Short covering lifts BTC to the 50% retracement of "
    "Saturday's flush leg after the liquidation cascade exhausts forced "
    "sellers into thin weekend books."
)


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 280):
        raise SystemExit(f"entry length {len(text)} outside 1-280 chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
