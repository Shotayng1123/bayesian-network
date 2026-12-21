# Causal Affirmative Debater: initial causal graph

## How I read the problem

All 14 variables are same-day, close-to-close changes, so the data carry no lead-lag ordering by themselves. I therefore take "a cause comes before its effect" to mean the order in which information is priced within a trading day:

1. Macro and policy news (scheduled data releases, central-bank communication, oil supply headlines) is priced first in rates and oil.
2. The broad equity market reprices next, then the narrower sector indices, then single stocks.
3. Quantities that are computed from, or priced off, other variables come after their inputs (VIX from S&P 500 options, credit funds from equity risk and Treasury yields).

The statistical graph in the causal metadata has only 9 edges and leaves HY, IG, GOLD and the link between rates and equities entirely unconnected. That is not credible for these asset classes, so I treat it as a sparse skeleton to be completed with domain knowledge, not as the final answer. I keep 7 of its 9 edges as they are and change 2, with reasons given below.

## Reasoning, block by block

### Rates and oil (the most exogenous nodes)

- **UST2Y -> UST10Y** (kept from causal metadata). The 2-year yield is the market's expectation of the policy rate. The 10-year yield is the average expected short rate plus a term premium, so policy-expectation news passes from the short end to the long end.
- **BRENT -> UST10Y**. Oil is the main daily driver of inflation compensation in long-dated yields. Brent moves in this window are dominated by supply and geopolitical headlines, which are external to US financial markets, so I treat BRENT as a root node.
- **VIX -> UST10Y**. Flight to safety: a rise in risk aversion increases demand for long Treasuries and lowers the term premium. This is the channel from equities to long yields. I route it through VIX (the risk-aversion gauge) instead of SP500 -> UST10Y directly, following principle 5.

### Dollar and gold

- **UST2Y -> USD**. The short-rate differential against other currencies is the standard daily driver of the Dollar Index.
- **BRENT -> USD** (kept from causal metadata). The US is a net petroleum exporter while the euro area and Japan, which make up most of the Dollar Index, are importers. An oil price rise is therefore a relative terms-of-trade gain for the dollar. The conventional reading is the reverse (a stronger dollar lowers the dollar price of oil), but with BRENT driven by supply headlines I side with the statistical result.
- **USD -> GOLD**. Gold is priced in dollars, so a stronger dollar mechanically lowers its dollar price and reduces non-US demand.
- **UST10Y -> GOLD**. The long yield is the opportunity cost of holding a non-yielding asset.

### Broad equity market and volatility

- **UST2Y -> SP500**. Policy-rate expectations move the discount rate and the growth outlook for all equities. Macro releases are priced in the front end of the curve first and the equity market reacts. This is the single link that connects the rates block to the equity block, which the statistical graph lacks.
- **SP500 -> VIX** (kept from causal metadata). VIX is computed from S&P 500 option prices, and index falls raise implied volatility (the leverage effect). VIX cannot be upstream of the index it is calculated from.

### Semiconductors, NVIDIA and the Nasdaq

I use SP500 as the observed proxy for the market-wide risk factor. That factor is the confounder of every equity node, so I make it an explicit parent instead of drawing links among the narrower nodes that it would explain (principle 1).

- **SP500 -> NVDA**. Market beta. NVIDIA is a single-digit percentage of the S&P 500, so most of the co-movement is the common market factor acting on NVIDIA, not NVIDIA moving the index.
- **SP500 -> SOX**. Market beta of the other semiconductor companies, which is separate from NVIDIA.
- **NVDA -> SOX**. NVIDIA is the largest constituent of the SOX and the bellwether for AI hardware demand. Its company-specific news (earnings, export rules, product cycles) reprices the whole sector.
- **SOX -> NASDAQ** (kept from causal metadata). Semiconductors are a large share of the Nasdaq Composite, so this is a compositional link from constituents to index.
- **SP500 -> NASDAQ** (kept from causal metadata). The broad market factor drives the non-semiconductor part of the Nasdaq.
- **VIX -> NASDAQ** (kept from causal metadata). For a given S&P 500 move, a rise in risk aversion hits high-beta, long-duration growth stocks harder, so the Nasdaq under-performs.

**Change 1 to the causal metadata: NASDAQ -> NVDA is replaced.** An index does not cause its own largest constituent. The statistical graph also has no link at all between NVDA and SOX, which cannot be right given that NVDA is the largest SOX member. I replace the edge with SP500 -> NVDA and NVDA -> SOX -> NASDAQ. The dependence between NASDAQ and NVDA that the algorithm found is preserved, but it now runs through a stated mechanism (principle 5).

### Credit

- **SP500 -> HY**. High-yield bonds are close to equity in the capital structure. A fall in equity value raises default risk and widens spreads (the Merton link).
- **VIX -> HY**. A rise in the risk premium widens credit spreads beyond what the equity move alone implies.
- **UST2Y -> HY**. A high-yield fund has a duration of about three years, so its price falls when short-to-medium Treasury yields rise.
- **UST10Y -> IG**. An investment-grade fund has a long duration, so the 10-year yield is the dominant driver of its price.
- **HY -> IG**. The spread part of investment-grade returns shares the credit risk premium that is repriced most strongly in high yield. I route equity risk to IG through HY (SP500 -> HY -> IG) instead of adding SP500 -> IG and VIX -> IG (principle 5).

### The neoclouds

- **SOX -> CRWV**. CoreWeave's revenue is rented GPU capacity, so its share price follows AI hardware demand, for which SOX is the sector factor. NVIDIA's influence on CoreWeave (supplier and shareholder) runs through NVDA -> SOX -> CRWV.
- **HY -> CRWV**. CoreWeave finances its build-out with high-yield bonds and secured loans. When the high-yield market weakens, its refinancing cost rises and its equity is marked down. This is the financing channel into the neocloud sector.
- **SOX -> NBIS** (kept from causal metadata). Same AI hardware demand channel as for CoreWeave.
- **CRWV -> NBIS**. See change 2.

**Change 2 to the causal metadata: NBIS -> CRWV is reversed to CRWV -> NBIS.** CoreWeave is the larger company, the most widely followed and the main debt issuer of the sector. Its earnings, guidance and financing news set the price of the neocloud business model, and Nebius is repriced as the smaller peer. A purely statistical algorithm cannot determine the direction of this edge from same-day data without a further assumption, and I judge the bellwether-to-follower direction to be the more plausible one. I state openly that this is the edge on which the data and my domain reading disagree, and that both companies are also driven by a common "neocloud sentiment" factor that is not in V. SOX and HY are the observed proxies for it and are parents of the pair.

## Edges I considered and left out

- **NVDA -> SP500 and NVDA -> NASDAQ** (index composition). Both are literally true as arithmetic. Including NVDA -> SP500 together with SP500 -> NVDA would create a cycle, and I judge the market factor to be the larger share of the co-movement. The NVDA -> NASDAQ effect is carried by NVDA -> SOX -> NASDAQ.
- **SP500 -> BRENT** (growth expectations driving oil demand). Real, but weaker on a daily basis than supply news. I keep BRENT as a root node, as in the causal metadata.
- **VIX -> GOLD and VIX -> USD** (safe-haven demand). The sign of both was unstable in this period, so I do not assert a direct edge.
- **NBIS or CRWV -> any index**. Neither company is large enough for its own news to move a broad index on a normal day. In this graph they are effects of sector and credit conditions, not causes of index moves.

## Check against the five principles

1. Confounders: the market factor (SP500), the policy-rate factor (UST2Y) and the AI hardware factor (SOX) are explicit common parents.
2. Temporal order: macro news, then rates and oil, then the broad market, then sectors, then single stocks; computed quantities come after their inputs.
3. Every edge has a stated mechanism above.
4. Acyclic. One valid topological order is: UST2Y, BRENT, SP500, NVDA, SOX, VIX, NASDAQ, UST10Y, USD, GOLD, HY, IG, CRWV, NBIS.
5. All 14 nodes are included and none is isolated. Indirect paths are used in place of direct links where a mediator exists.

## Proposed causal graph (24 edges)

- UST2Y -> UST10Y
- UST2Y -> USD
- UST2Y -> SP500
- UST2Y -> HY
- BRENT -> USD
- BRENT -> UST10Y
- SP500 -> VIX
- SP500 -> NVDA
- SP500 -> SOX
- SP500 -> NASDAQ
- SP500 -> HY
- NVDA -> SOX
- SOX -> NASDAQ
- SOX -> CRWV
- SOX -> NBIS
- VIX -> NASDAQ
- VIX -> HY
- VIX -> UST10Y
- UST10Y -> IG
- UST10Y -> GOLD
- USD -> GOLD
- HY -> IG
- HY -> CRWV
- CRWV -> NBIS
