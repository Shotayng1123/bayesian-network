# Addition to the protocol: the cause of the default, and the peer channel

Written on 23 December 2026, before any pre-filing move or sector move of
any episode was looked at. The results already seen at this point are those
in `results.md` (post-filing moves and the pooled averages, including the
pooled average of the 21 days before filing). No per-episode pre-filing
figure and no sector figure had been calculated.

## Why

A default is not a root cause. What follows depends on why it happened.
Two causes are separated:

- **Market-wide funding freeze.** Credit markets are already pulling back,
  and the company can no longer raise money.
- **Company-specific.** Credit markets are functioning, and the company
  fails on its own revenue, costs or conduct. This is the case where
  lenders may stop funding companies with the same business model.

## Rule for labelling the cause of each past episode

Measured on market conditions before the filing, so it cannot be read off
the outcome:

- Take the high-yield bond fund's move over the 63 trading days (about
  three months) ending at the last close before the filing.
- Rank it among all 63-trading-day moves of that fund since 2 January 2001.
- Below the 25th percentile: **market-wide funding freeze**. Otherwise:
  **company-specific**.

The same test over 21 trading days is reported as a check.

This labels the market backdrop, not the legal or accounting cause. An
episode with fraud can fall in either group; the fraud flag stays separate.

## Peer channel

For each episode, one listed index stands for the defaulter's own sector:

| Episodes | Sector index |
|---|---|
| Global Crossing, NTL, Adelphia with WorldCom | Nasdaq Telecommunications index |
| Enron, NRG, Mirant, Calpine | PHLX Utility Sector index |
| SunEdison, Sunnova | Invesco Solar ETF |

The measure is the sector index's move over the window minus the S&P 500's
move over the same window, in percentage points, and its rank among all
21-day values of that same difference since 2001 (since 2008 for solar).

## Network

Cause (root) -> Nebius default (fixed at "happens") -> market reaction
(three states, as before) -> asset moves.

- **Cause weights.** The starting weight of each cause is the share of
  past episodes with that label. These are weights given that a default has
  happened. A user may change them; a cause set to zero drops out and the
  other is scaled to 100%.
- **Market reaction given the cause.** The share of that cause's episodes
  in each state.
- **Asset moves.** As before, the average per state across all episodes.
  This assumes that, once the state is known, the cause adds nothing
  further. The moves measured directly by cause are reported beside it so
  the assumption can be judged.
- **Peer channel.** The sector-minus-market move is reported by cause and
  by state.
