# Causal Affirmative Debater: initial causal graph

## How I built the graph

I started from the 16 edges in the causal metadata (CMD), kept those that have a clear economic mechanism, and changed the ones that do not. Three things about the data shape every choice below.

- **No within-day time order.** Every variable is a change from one close to the next on the same day, so the data cannot show which variable moved first. I therefore set the order from mechanism: broad drivers come before the things they are a part of or a price input to, and a small single stock comes after the sector it belongs to.
- **Hidden common causes.** Growth news, Federal Reserve expectations, risk appetite and the "AI trade" are not in V. Where two nodes move together only because of one of these, I either route the link through the node in V that carries that driver or drop the link, rather than draw a direct arrow.
- **The CMD is not a DAG as given.** It contains both USD -> UST2Y and UST2Y -> USD, which is a two-node cycle. One of the two has to go.

I could not test conditional independences myself (I have only five sample rows), so every departure from the CMD below rests on domain knowledge, and I say so each time.

## Block 1: rates, dollar, oil, gold

- **UST2Y -> UST10Y (kept).** The 2-year yield is the market's reading of the Fed's path over the next two years. The 10-year yield is that expected path plus a term premium, so changes in policy expectations pass from the short end to the long end.
- **BRENT -> UST10Y (CMD direction reversed).** The CMD has UST10Y -> BRENT. Daily oil moves come mostly from supply and geopolitical news that Treasury yields do not cause. Oil does feed inflation expectations, which are a component of the 10-year yield. The reverse story (yields move oil) is really a hidden growth factor moving both, so I orient the arrow from the more exogenous variable.
- **UST2Y -> USD (kept); USD -> UST2Y (dropped).** This resolves the cycle. Short-rate differentials are the standard driver of the dollar: higher expected US policy rates attract capital into dollars. The dollar's effect back on the 2-year yield, through import prices and then the Fed, is slow and weak at a daily horizon.
- **USD -> GOLD (kept).** Gold is priced in dollars, so a stronger dollar lowers its dollar price mechanically, and the two also compete as reserve assets.
- **SOX -> GOLD (dropped).** There is no mechanism by which semiconductor share prices set the gold price. The association the algorithm found is most likely a hidden common cause (liquidity and speculative risk appetite lifting or sinking both). By principle 1 that is not a direct causal edge. I flag this as an association in the data that my graph deliberately does not represent.

## Block 2: credit

- **UST2Y -> IG and UST10Y -> IG (kept).** This is bond arithmetic. An investment-grade bond fund holds fixed-coupon bonds across the curve, so its price falls when yields rise. Two points on the curve are needed because the fund is exposed to both level and slope.
- **HY -> IG (kept).** After rates are accounted for, what is left in the IG price is the credit spread. The high-yield fund is the purest carrier in V of the credit risk premium, and repricing of default risk shows up there first and largest, then in IG spreads.
- **SP500 -> HY (added, knowledge-based).** In the CMD, HY has no parent and no link to equities. High-yield debt is a claim on the same corporate assets as equity, so a fall in equity values raises default risk and lowers HY prices. This also gives the chain SP500 -> HY -> IG instead of a direct SP500 -> IG edge (principle 5).
- **No UST -> HY edge.** I considered it. High-yield bonds are short-dated, and when yields rise on good growth news their spreads tighten, which offsets the rate effect. The CMD found no such link and I agree.

## Block 3: equities and volatility

- **SP500 -> VIX (kept).** The VIX is computed from S&P 500 option prices, and falls in the index raise implied volatility (the leverage effect).
- **SP500 -> SOX (added, knowledge-based).** The CMD has no link between the two except through their common child NASDAQ, which as a DAG says the broad market and the semiconductor sector are unrelated on their own. That is not credible: semiconductors are high-beta cyclical stocks exposed to the same market-wide risk factor. I orient it from the broad factor to the sector.
- **SP500 -> NASDAQ, SOX -> NASDAQ, VIX -> NASDAQ (all kept).** The Nasdaq Composite is, in effect, the broad US market plus a heavy tilt to technology and semiconductors. SP500 carries the market-wide part, SOX carries the semiconductor tilt, and VIX carries the extra sensitivity of long-duration growth stocks to changes in risk aversion. The direct SP500 -> NASDAQ edge stays even with SP500 -> SOX -> NASDAQ, because most of the Nasdaq is not semiconductors.
- **NASDAQ -> NVDA (kept) and SOX -> NVDA (added, knowledge-based).** NVIDIA is a high-beta stock whose daily move is mostly the technology factor (NASDAQ), plus semiconductor-specific news such as export controls, foundry results and AI chip demand (SOX). This is my least comfortable orientation: NVIDIA is one of the largest weights in all three indices, so part of the true effect runs from NVDA to the indices. A DAG allows one direction only, and I keep the top-down one for consistency with the rest of the graph and with the CMD.

## Block 4: the neoclouds

- **SOX -> NBIS (kept).** Nebius is a small company whose business is renting out GPUs. News about AI hardware demand moves the semiconductor index and reprices Nebius. The reverse is not plausible given its size.
- **SOX -> CRWV (added, knowledge-based).** The same mechanism applies to CoreWeave. This is principle 1 applied to the CMD edge NBIS -> CRWV: part of the co-movement of the two neoclouds is a common cause, the AI hardware cycle, and that should be drawn as SOX -> NBIS and SOX -> CRWV.
- **CRWV -> NBIS (CMD direction reversed, knowledge-based).** Beyond the semiconductor cycle, the two share a neocloud-specific factor that is not in V: GPU rental prices, the availability of debt financing for GPU fleets, and hyperscaler contract news. An edge between them has to stand in for it. CoreWeave is the larger and more closely followed of the two and the sector bellwether, so news that reprices the neocloud business model usually arrives through CoreWeave and spills over to Nebius. With SOX pointing to both, the data cannot distinguish the two directions for this edge, so this is a pure domain judgement and the edge I most expect to be contested.

I considered NVDA -> NBIS and NVDA -> CRWV (NVIDIA is their supplier and a shareholder in both) and left them out: SOX already carries the AI hardware demand signal, and the CMD found no direct NVDA link to either stock.

## Summary of changes from the CMD

| Change | Edge | Basis |
|---|---|---|
| Dropped | USD -> UST2Y | Removes the cycle; rates drive the dollar |
| Dropped | SOX -> GOLD | No mechanism; hidden common cause |
| Reversed | UST10Y -> BRENT becomes BRENT -> UST10Y | Oil is the more exogenous variable |
| Reversed | NBIS -> CRWV becomes CRWV -> NBIS | CoreWeave is the bellwether |
| Added | SP500 -> SOX | Market factor drives the sector |
| Added | SP500 -> HY | Credit and equity are claims on the same assets |
| Added | SOX -> NVDA | Semiconductor-specific news |
| Added | SOX -> CRWV | Common cause of the two neoclouds |

The other 12 CMD edges are kept as given.

## Known weak points

- The graph has no edge from rates to equities. The CMD found none, and the sign of that relationship is unstable, so I did not add one. The two halves of the graph connect only through SP500 -> HY -> IG.
- All four added edges and both reversals come from domain knowledge, not from a test on the data.
- NASDAQ -> NVDA and CRWV -> NBIS are the two orientations where the opposite direction has a real argument.

## Acyclicity check

The graph is a DAG. One valid ordering in which every edge points forward is: BRENT, UST2Y, UST10Y, USD, GOLD, SP500, VIX, SOX, NASDAQ, NVDA, CRWV, NBIS, HY, IG. All 14 nodes in V appear.

## Proposed causal graph (18 edges)

- UST2Y -> UST10Y
- BRENT -> UST10Y
- UST2Y -> USD
- USD -> GOLD
- UST2Y -> IG
- UST10Y -> IG
- HY -> IG
- SP500 -> HY
- SP500 -> VIX
- SP500 -> SOX
- SP500 -> NASDAQ
- VIX -> NASDAQ
- SOX -> NASDAQ
- NASDAQ -> NVDA
- SOX -> NVDA
- SOX -> NBIS
- SOX -> CRWV
- CRWV -> NBIS
