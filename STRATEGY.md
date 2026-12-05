# Strategy — ETH Tomorrow: Sharpest Price Call Wins $3

## Chosen call

**Long: ETH to $1,340 tomorrow** (from ~$1,291 at entry time).

## Live anchor price

- ETH ~$1,291 — Hyperliquid $1,290.95, CoinGecko $1,292.73
- Fetched 2026-12-05 23:25 WIB (16:25 UTC) by the parent session; hardcoded into `main.py` (the graded program is deterministic and stdlib-only, no network).

## Thesis (one mechanism)

The flush cleared the leveraged-long book: stops cascaded below $1,300, open interest fell, funding reset positive → flat-to-negative, and a spot bid shelf at $1,280–$1,290 absorbed the flush and held. Forced selling is spent; with funding now negative, shorts pay to stay short and buy back — short covering is the next flow, lifting ETH back toward $1,340, the level that capped the last two bounces.

## Invalidation

Hourly close below **$1,275** — breaks the bid shelf the whole thesis rests on and reopens the liquidation cascade.

## Revision note (reviser session, 2026-12-05 ~23:30 WIB)

What changed vs the builder version, and why:

1. **Dropped "With BTC holding its range"** — a vague, unverified condition on another asset that hedged the single view (criterion 3). The thesis now stands on ETH's own flows only.
2. **Replaced "fresh spot buying" with a named flow** — "short covering: with funding negative, shorts pay to stay short and buy back" (criterion 2). Negative funding is a concrete, checkable driver of the covering flow; "fresh spot buying" named nobody and explained nothing.
3. **Gave the shelf a causal verb** — "absorbed the flush and held" instead of "held through the flush": the shelf did work (absorbed forced selling), which is the reason the next move is up rather than sideways.
4. **Cut the restatement** — "the forced selling is done" duplicated "cleared the leveraged-long book"; now "the forced selling is spent" closes the flush sentence once. "Back toward $1,340" trimmed to "toward $1,340" (the target is already stated in sentence one).
5. **Kept unchanged**: the call ($1,340), the target justification (level that capped the last two bounces — it earns its place as the only level-based reason for that exact number), and the invalidation (hourly close below $1,275, tied to the shelf the thesis rests on).

Result: 522 → 552 chars, still inside the 1–600 gate. Candidate B (short to $1,220) was not revisited: A remains sharper for the same reasons as before, and the revision widened the gap on mechanism (criterion 2) rather than narrowing it.

## Why Candidate A won over Candidate B (short to $1,220)

A names three concrete, checkable moving parts (OI flush, funding reset, spot shelf) all pointing one way, and its invalidation is the exact level that falsifies its own mechanism. B's mechanism leans on "sellers own the order book" — closer to restating direction — and its invalidation is less tightly coupled to its thesis. Both are single-view, unhedged, and tight (~500 chars); A is the sharper argument against the judge's criteria, in order: clear call + thesis + invalidation, causal mechanism, single view, precise checkable invalidation, tight prose.
