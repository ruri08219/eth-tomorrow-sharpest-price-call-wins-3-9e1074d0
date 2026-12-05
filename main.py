#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3.

Writes a single short ETH forecast for tomorrow to /output/entry.txt.
Deterministic, stdlib-only, no network access. The call is hardcoded from
live prices fetched 2026-12-05 23:25 WIB (ETH ~$1,291: Hyperliquid $1,290.95,
CoinGecko $1,292.73).
"""

import os

ENTRY = (
    "ETH trades to $1,340 tomorrow. The flush to $1,291 cleared the "
    "leveraged-long book: stops cascaded below $1,300, open interest fell, "
    "and funding reset from positive to flat-to-negative \u2014 the forced "
    "selling is done while a shelf of spot bids at $1,280\u2013$1,290 held "
    "through the flush. With BTC holding its range, short covering plus "
    "fresh spot buying lifts ETH back toward $1,340, the level that capped "
    "the last two bounces. Wrong if ETH closes an hour below $1,275: that "
    "breaks the shelf and reopens the liquidation cascade."
)


def main():
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    final_path = "/output/entry.txt"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, final_path)


if __name__ == "__main__":
    main()
