# Candidates — ETH Tomorrow: Sharpest Price Call Wins $3

Anchor price: ETH ~$1,291 (Hyperliquid $1,290.95, CoinGecko $1,292.73), fetched 2026-12-05 23:25 WIB.

## Candidate A — LONG to $1,340 (SHIPPED, REVISED)

Revised entry (reviser session, 2026-12-05 ~23:30 WIB) — this is the shipped text:

> ETH trades to $1,340 tomorrow. The flush to $1,291 cleared the leveraged-long book: stops cascaded below $1,300, open interest fell, and funding reset from positive to flat-to-negative — the forced selling is spent. A shelf of spot bids at $1,280–$1,290 absorbed the flush and held, so the next flow is short covering: with funding negative, shorts pay to stay short and buy back, lifting ETH toward $1,340, the level that capped the last two bounces. Wrong if ETH closes an hour below $1,275: that breaks the shelf and reopens the liquidation cascade.

- Characters: 552
- View: long. Mechanism: liquidation flush + funding reset + spot bid shelf absorbing the flush + short covering forced by negative funding. Invalidation: hourly close below $1,275.

Builder version (superseded, 522 chars):

> ETH trades to $1,340 tomorrow. The flush to $1,291 cleared the leveraged-long book: stops cascaded below $1,300, open interest fell, and funding reset from positive to flat-to-negative — the forced selling is done while a shelf of spot bids at $1,280–$1,290 held through the flush. With BTC holding its range, short covering plus fresh spot buying lifts ETH back toward $1,340, the level that capped the last two bounces. Wrong if ETH closes an hour below $1,275: that breaks the shelf and reopens the liquidation cascade.

What the revision fixed: dropped the vague "With BTC holding its range" hedge (a condition on another asset that diluted the single view); replaced hand-wavy "fresh spot buying" with the named flow "short covering: with funding negative, shorts pay to stay short and buy back"; gave the shelf a causal verb ("absorbed the flush and held"); cut the "forced selling is done" restatement. Same call, target, and invalidation.

## Candidate B — SHORT to $1,220 (not shipped)

> ETH falls to $1,220 tomorrow. Losing $1,300 broke the last defended level: the flush liquidated longs, yet spot ETF flows are still net sellers, funding has not reset, and every bounce is sold into — sellers, not buyers, own the order book. BTC is leading the move down and ETH, the higher-beta leg, follows it lower, with no real bid wall until $1,220, where the next liquidation cluster sits. Wrong if ETH reclaims $1,330 on an hourly close: that would mean buyers stepped in and the breakdown failed.

- Characters: 503
- View: short. Mechanism: breakdown below $1,300 + persistent ETF selling + no funding reset + BTC-led downside. Invalidation: hourly close reclaiming $1,330.

## Why A won

A's mechanism is sharper and more checkable: it names three distinct, concrete moving parts (open-interest flush, funding reset, spot bid shelf at $1,280–$1,290) that all point the same way, and its invalidation is tied to the exact shelf the thesis rests on — break $1,275 on an hourly close and the thesis is dead by its own logic. B leans more on "sellers own the book" (a restatement of direction) and its invalidation ($1,330 reclaim) is less tightly coupled to its mechanism. A also argues a single view at full strength with no hedging. The revision widened this gap: A now also names the covering flow (negative funding forcing shorts to buy back) while B still leans on the BTC-led-downside crutch.
