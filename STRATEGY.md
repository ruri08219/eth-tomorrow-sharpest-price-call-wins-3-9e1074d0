# Strategy — ETH Tomorrow: Sharpest Price Call Wins $3

## Chosen call

**Long: ETH to $1,340 tomorrow** (from ~$1,291 at entry time).

## Live anchor price

- ETH ~$1,291 — Hyperliquid $1,290.95, CoinGecko $1,292.73
- Fetched 2026-12-05 23:25 WIB (16:25 UTC) by the parent session; hardcoded into `main.py` (the graded program is deterministic and stdlib-only, no network).

## Thesis (one mechanism)

The flush cleared the leveraged-long book: stops cascaded below $1,300, open interest fell, funding reset positive → flat-to-negative, and a spot bid shelf at $1,280–$1,290 held through the flush. Forced selling is done; with BTC holding its range, short covering plus fresh spot buying lifts ETH back toward $1,340, the level that capped the last two bounces.

## Invalidation

Hourly close below **$1,275** — breaks the bid shelf the whole thesis rests on and reopens the liquidation cascade.

## Why Candidate A won over Candidate B (short to $1,220)

A names three concrete, checkable moving parts (OI flush, funding reset, spot shelf) all pointing one way, and its invalidation is the exact level that falsifies its own mechanism. B's mechanism leans on "sellers own the order book" — closer to restating direction — and its invalidation is less tightly coupled to its thesis. Both are single-view, unhedged, and tight (~500 chars); A is the sharper argument against the judge's criteria, in order: clear call + thesis + invalidation, causal mechanism, single view, precise checkable invalidation, tight prose.
