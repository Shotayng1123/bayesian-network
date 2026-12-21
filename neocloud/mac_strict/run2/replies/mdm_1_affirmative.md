# Affirmative Debater: initial causal graph

## 1. How I read the inputs

**The data.** Every observation is a same-day, close-to-close change. The data therefore cannot show which variable moved first within a day. To respect temporal order (principle 2) I rely on when information normally arrives and on how each variable is constructed:

- Scheduled macro releases and central-bank communication reach the rates market first (most US data are published before the equity cash session opens).
- Oil is set in a global market driven largely by supply and geopolitics, which the US bond market does not control day to day.
- VIX is computed from S&P 500 option prices, so it cannot move ahead of the S&P 500 information it is built from.
- Bond-fund prices (HY, IG) are valued from yields and credit spreads, so they sit downstream of both.

**The causal metadata (CMD).** I treat the 16 CMD edges as evidence about which pairs are directly dependent. I treat their directions as weaker evidence, because direction between same-day variables is the hardest thing for a statistical algorithm to identify. Three features of the CMD need repair:

1. It contains a cycle: `USD -> UST2Y` and `UST2Y -> USD`. A DAG cannot hold both.
2. It contains two economically implausible edges: `SOX -> GOLD` and `UST10Y -> BRENT`.
3. It omits adjacencies that the construction of the variables makes almost certain: nothing links SP500 to SOX, nothing links SOX to NVDA, and HY has no parent at all even though high-yield bonds are the most equity-like bonds.

**One organising rule for the equity block.** Each index and its constituents affect each other within a day, so a DAG needs one consistent convention. I use the standard factor view: diversified indices proxy common factors, and common factors sit upstream of narrower sectors and single names. The broad market factor explains most of a single stock's daily variance, while one stock's own news explains only a small share of a broad index's variance. So the direction that carries most of the variation is factor to stock.

## 2. Edge-by-edge reasoning

### Rates, dollar, oil

- **UST2Y -> UST10Y** (kept from CMD). The 2-year yield is the market's reading of the policy-rate path. The 10-year yield is that path plus a term premium, so policy expectations are an input to it.
- **UST2Y -> USD** (kept; the reverse `USD -> UST2Y` is removed to break the cycle). Short-rate differentials are the main daily driver of the dollar. The reverse channel (dollar to import prices to policy) works over months, not within a day.
- **BRENT -> UST10Y** (CMD edge reversed). Oil moves inflation expectations, which are a component of the nominal 10-year yield. The CMD direction would have a Treasury yield setting the world oil price, which fails on mechanism. The adjacency the algorithm found is kept.
- **UST2Y -> SP500** (added). Policy expectations are a discount-rate and growth input to equity valuation, and the information usually reaches the rates market first. This is a theory-based addition: the CMD found no rates-to-equity edge, probably because the sign of the daily relationship changes between "good news is good" and "good news is bad" days and averages out.
- **VIX -> UST10Y** (added). On equity-stress days investors move into long Treasuries, pushing the 10-year yield down. The sample row for 2026-10-22 shows the pattern: equities fall sharply, VIX rises 2.35 points, the 10-year yield falls 17 bp. This is also a theory-based addition. It does not create a cycle with the previous edge, because the path is UST2Y -> SP500 -> VIX -> UST10Y.

### Broad equity and volatility

- **SP500 -> VIX** (kept). VIX is derived from S&P 500 option prices, and falling prices raise implied volatility (the leverage effect).
- **SP500 -> SOX** (added). Semiconductors are a high-beta sector, so the market factor is a parent of the sector. Without this edge SP500 and SOX would be unconditionally independent in the CMD graph (they meet only at the collider NASDAQ), which is not credible for two US equity indices.
- **SP500 -> NASDAQ** (kept) and **SOX -> NASDAQ** (kept). The Nasdaq Composite behaves as the broad market plus a technology and semiconductor tilt. These two parents are those two components.
- **VIX -> NASDAQ** (kept). SP500 is a confounder of VIX and NASDAQ, and the graph already accounts for it (SP500 -> VIX, SP500 -> NASDAQ). The CMD edge survived that conditioning, and there is a mechanism for the remainder: when implied volatility rises by more than the S&P move explains, investors cut high-beta, long-duration growth exposure first.

### Semiconductors and neoclouds

- **SOX -> NVDA** (added) and **NASDAQ -> NVDA** (kept). NVIDIA loads on the semiconductor factor, which is the missing adjacency. It also loads on the wider large-cap technology factor, because its main customers are the hyperscalers that dominate the Nasdaq, and their capital-spending news moves NVIDIA. Reversing these edges instead (NVDA -> SOX -> NASDAQ) would create a cycle with NASDAQ -> NVDA.
- **SOX -> NBIS** (kept). Nebius's business is renting GPU capacity, so its valuation follows the AI-hardware demand cycle that SOX proxies. I do not add a direct NVDA -> NBIS edge: the CMD found no such adjacency, and the supplier link is already carried by the shared parent SOX (principle 5).
- **NBIS -> CRWV** (kept). The two companies share a neocloud-specific factor (contract wins, GPU financing terms, the debt-funded build-out model) that is not a variable in V. News about one is read across to the other. The CMD result says that once NBIS is known, SOX tells us nothing more about CRWV, so NBIS sits between the sector and CRWV. This is the least certain direction in my graph. Read-across runs both ways in practice and CoreWeave is the larger company, so I keep the direction the data support and do not claim more for it.

### Credit

- **SP500 -> HY** (added) and **VIX -> HY** (added). In structural credit models a firm's default risk rises when its equity value falls and when volatility rises, and high-yield spreads respond to both. In the CMD HY has no parent, which would make high-yield bond prices exogenous to the equity market.
- **HY -> IG** (kept). Investment-grade bonds carry a smaller dose of the same credit-spread factor. HY is the best available proxy for that factor.
- **UST10Y -> IG** and **UST2Y -> IG** (both kept). An investment-grade bond fund's price is mostly a function of Treasury yields. The fund holds bonds across maturities, so it has exposure to both the short and the long part of the curve. I keep the direct UST2Y edge instead of routing everything through UST10Y because the algorithm retained it alongside UST10Y.
- I add no Treasury-to-HY edge. High-yield duration is short and the CMD found no such adjacency.

### Gold

- **USD -> GOLD** (kept). Gold is priced in dollars, so a stronger dollar mechanically lowers its dollar price.
- **VIX -> GOLD** (replaces `SOX -> GOLD`). There is no mechanism by which chip stocks set the gold price. A common cause is more plausible (principle 1): shifts in risk appetite and forced deleveraging hit crowded positions in both. In my graph that common cause runs SP500 -> SOX on one side and SP500 -> VIX -> GOLD on the other. The sign of the VIX effect on gold can differ between safe-haven days and liquidation days, but the dependence is real.

## 3. Summary of changes against the CMD

| CMD edge | Treatment |
|---|---|
| NBIS -> CRWV | Kept |
| SOX -> NBIS | Kept |
| SOX -> NASDAQ | Kept |
| SOX -> GOLD | Replaced by VIX -> GOLD |
| NASDAQ -> NVDA | Kept |
| SP500 -> NASDAQ | Kept |
| SP500 -> VIX | Kept |
| HY -> IG | Kept |
| USD -> GOLD | Kept |
| USD -> UST2Y | Removed (cycle with UST2Y -> USD) |
| VIX -> NASDAQ | Kept |
| UST2Y -> IG | Kept |
| UST2Y -> USD | Kept |
| UST2Y -> UST10Y | Kept |
| UST10Y -> IG | Kept |
| UST10Y -> BRENT | Reversed to BRENT -> UST10Y |

Edges added from domain knowledge, with no CMD support: SP500 -> SOX, SOX -> NVDA, SP500 -> HY, VIX -> HY, UST2Y -> SP500, VIX -> UST10Y.

**Acyclicity check.** Every edge below runs forward in this ordering: BRENT, UST2Y, USD, SP500, VIX, UST10Y, SOX, NASDAQ, NVDA, NBIS, CRWV, HY, IG, GOLD. All 14 variables in V appear in the graph. BRENT and UST2Y are the only roots.

## 4. Proposed causal graph

- UST2Y -> UST10Y
- UST2Y -> USD
- UST2Y -> SP500
- UST2Y -> IG
- BRENT -> UST10Y
- USD -> GOLD
- SP500 -> VIX
- SP500 -> SOX
- SP500 -> NASDAQ
- SP500 -> HY
- VIX -> NASDAQ
- VIX -> HY
- VIX -> UST10Y
- VIX -> GOLD
- SOX -> NASDAQ
- SOX -> NVDA
- SOX -> NBIS
- NASDAQ -> NVDA
- NBIS -> CRWV
- UST10Y -> IG
- HY -> IG
