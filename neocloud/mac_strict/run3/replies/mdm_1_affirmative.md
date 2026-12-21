# Causal Affirmative Debater: initial causal graph

## 1. How I read the inputs

All 14 variables are close-to-close changes over the same trading day, so the data carry no within-day ordering. "Cause before effect" (principle 2) therefore has to come from how each price is formed:

- **Mechanical construction.** A bond fund price is a function of Treasury yields plus a credit spread. VIX is computed from S&P 500 option prices. These fix a direction regardless of what a correlation-based algorithm returns.
- **Exogeneity of the shock source.** Oil supply news, central-bank and macro-data news enter through oil and the front end of the Treasury curve first, then get priced into everything else.
- **Size and breadth.** A broad index carries the market-wide factor that every constituent loads on. A company that is a fraction of a percent of an index cannot be a meaningful direct cause of that index's daily move.

I treat the statistical graph G_C as evidence about which pairs are directly dependent (the skeleton), and I use the three rules above to decide direction. Where G_C's direction contradicts a mechanical fact, I reverse it and say so.

The resulting graph has four layers: macro (oil, rates, dollar) -> broad equity market and its volatility -> credit -> the technology / semiconductor / neocloud chain, with gold as a sink.

## 2. Edge-by-edge rationale

### Macro layer

- **BRENT -> UST2Y** and **BRENT -> UST10Y.** Oil moves are dominated by supply and geopolitical news that is external to US financial markets. An oil jump raises expected inflation, which reprices the expected policy path (2-year) and the inflation compensation in long yields (10-year). The sampled row for 2026-11-12 shows the pattern: Brent +4.6%, 2-year +13 bp, 10-year +12 bp. G_C has UST10Y -> BRENT; I keep the adjacency and reverse the direction, because a Treasury yield does not move a barrel of oil.
- **UST2Y -> UST10Y.** The 2-year yield is the market's estimate of the policy rate over the next two years. The 10-year yield is that same expected path extended, plus a term premium. Front-end repricing therefore transmits to the long end. Same as G_C.
- **UST2Y -> USD.** The dollar index responds to the US short-rate differential against other currencies. G_C has USD -> UST2Y; I reverse it, because rate expectations are set by macro and policy news and the currency reprices on them.

### Broad equity market and volatility

- **UST10Y -> SP500.** The long yield is the discount rate for equity cash flows and the main carrier of macro news into equities. G_C contains no rates-to-equity edge with this direction; I add it because without it the rates block and the equity block would be joined only through VIX, which is not credible.
- **SP500 -> VIX.** VIX is calculated from S&P 500 option prices, and implied volatility rises when the index falls (the leverage effect). G_C has VIX -> SP500; I reverse it on mechanical grounds. VIX is a derived quantity of the S&P 500 market, not an independent driver of it.
- **SP500 -> NASDAQ.** The S&P 500 carries the market-wide risk factor; the Nasdaq Composite is a higher-beta, technology-heavy portfolio that loads on it. Same as G_C. I drop G_C's VIX -> NASDAQ: once SP500 is a parent of both, VIX adds no separate mechanism (principle 1, SP500 is the common cause).

### Technology, semiconductors, neoclouds

- **NASDAQ -> SOX** and **SP500 -> SOX.** Semiconductors are a sub-sector of the technology factor (NASDAQ -> SOX). They are also unusually exposed to the global trade and capital-spending cycle, which is a market-wide theme in this sample (it starts in the April 2025 tariff episode), hence the direct SP500 -> SOX edge, which G_C also finds. G_C has SOX -> NASDAQ; I reverse it so that the chain runs from the broad factor to the narrower one consistently.
- **SOX -> NVDA** and **NASDAQ -> NVDA.** NVIDIA loads on the semiconductor factor and on the large-cap technology factor. Both edges are in G_C with this direction.
- **NVDA -> CRWV.** NVIDIA is CoreWeave's GPU supplier and a shareholder, and its results and guidance are the market's main signal about AI compute demand. Not in G_C; I add it as the specific mechanism linking the GPU supplier to its largest listed neocloud customer.
- **NASDAQ -> CRWV.** CoreWeave is a high-beta growth stock that moves with the technology factor. Same as G_C.
- **SOX -> NBIS.** Nebius moves with the AI-hardware factor. Same as G_C.
- **CRWV -> NBIS.** CoreWeave is the larger and more heavily traded of the two and acts as the sector's bellwether: its contracts, financing and guidance reprice the whole neocloud group. G_C has NBIS -> CRWV. I keep the adjacency and reverse the direction. The two stocks are near-symmetric peers, so a statistical orientation between them is fragile, and the bellwether argument points the other way.
- I drop **NBIS -> NASDAQ** from G_C. Nebius is far too small a weight to move the Nasdaq Composite. The dependence is explained by NASDAQ -> SOX -> NBIS and NASDAQ -> CRWV -> NBIS.

### Credit

- **UST2Y -> IG**, **UST10Y -> IG.** An investment-grade bond fund has long duration; its price falls mechanically when Treasury yields rise. G_C has UST2Y -> IG, and it has IG -> UST10Y, which I reverse for the same mechanical reason.
- **SP500 -> IG.** The other component of the fund price is the credit spread, which tightens when equity valuations rise (firm asset values move away from default). Same as G_C.
- **IG -> HY.** The high-yield fund shares the rate and general corporate-credit component already priced in investment grade. Same as G_C.
- **SP500 -> HY** and **VIX -> HY.** High-yield debt is the most equity-like part of credit. Its spread depends on equity value (SP500) and on equity volatility (VIX), as in structural credit models. Both edges are in G_C. I drop G_C's HY -> UST10Y: a high-yield fund does not set the Treasury yield, and the dependence is explained by UST10Y -> IG -> HY.
- **HY -> CRWV** and **HY -> NBIS.** Both neoclouds fund GPU and data-centre spending with large amounts of debt and convertible bonds, so the cost and availability of sub-investment-grade funding feeds directly into their equity value. G_C instead has HY -> NVDA and HY -> SOX. NVIDIA holds net cash, so I read those two edges as the same financing channel showing up one step removed, and I attach it to the levered borrowers where the mechanism operates.

### Gold

- **USD -> GOLD.** Gold is priced in dollars. Same as G_C.
- **UST10Y -> GOLD.** The long yield is the opportunity cost of holding a non-yielding asset.
- **VIX -> GOLD.** Safe-haven demand rises with market stress.
- I drop **SOX -> GOLD** from G_C. Semiconductor shares have no mechanism for moving gold; the dependence is explained by the common parents (rates and risk sentiment).

### Other G_C edges I do not keep

- **NVDA -> BRENT, NASDAQ -> BRENT, IG -> BRENT.** G_C makes oil a common effect of equities and credit. I make oil exogenous instead. The dependence is explained by the paths BRENT -> UST10Y -> SP500 -> NASDAQ -> NVDA and BRENT -> UST -> IG (principle 5).
- **VIX -> UST2Y.** With SP500 -> VIX and UST10Y -> SP500 in the graph, this edge would close a cycle (UST2Y -> UST10Y -> SP500 -> VIX -> UST2Y). I give priority to rates as the entry point of macro news.

## 3. Checks

- **All 14 nodes are present:** NBIS, CRWV, NVDA, SOX, NASDAQ, SP500, HY, IG, GOLD, BRENT, USD, VIX, UST2Y, UST10Y.
- **Acyclic.** Every edge points forward in this order: BRENT, UST2Y, USD, UST10Y, SP500, VIX, NASDAQ, IG, HY, SOX, NVDA, CRWV, NBIS, GOLD.
- **Relation to G_C (29 edges).** 13 kept with the same direction, 6 kept as adjacencies with the direction reversed (UST10Y–BRENT, USD–UST2Y, VIX–SP500, SOX–NASDAQ, NBIS–CRWV, IG–UST10Y), 10 dropped. I add 7 edges that G_C does not contain: BRENT -> UST2Y, UST10Y -> SP500, NVDA -> CRWV, HY -> CRWV, HY -> NBIS, UST10Y -> GOLD, VIX -> GOLD. Total: 13 + 6 + 7 = 26 edges.

## 4. Points I expect to be contested

- **Top-down versus bottom-up in equities.** NVIDIA is a large index weight, so NVDA -> SOX -> NASDAQ -> SP500 is a defensible alternative. I chose top-down because it is the only direction that is correct for the two small neocloud stocks and it matches most of G_C's orientations (SP500 -> NASDAQ, SP500 -> SOX, SOX -> NVDA, NASDAQ -> NVDA).
- **CRWV -> NBIS** against G_C's NBIS -> CRWV.
- **SP500 -> VIX** against G_C's VIX -> SP500, which also forces rates upstream of equities and removes the flight-to-quality edge from VIX to Treasuries.
- **BRENT as exogenous** against G_C's four arrows into BRENT.

## 5. Proposed graph

- BRENT -> UST2Y
- BRENT -> UST10Y
- UST2Y -> UST10Y
- UST2Y -> USD
- UST10Y -> SP500
- SP500 -> VIX
- SP500 -> NASDAQ
- SP500 -> SOX
- NASDAQ -> SOX
- SOX -> NVDA
- NASDAQ -> NVDA
- NVDA -> CRWV
- NASDAQ -> CRWV
- SOX -> NBIS
- CRWV -> NBIS
- UST2Y -> IG
- UST10Y -> IG
- SP500 -> IG
- IG -> HY
- SP500 -> HY
- VIX -> HY
- HY -> CRWV
- HY -> NBIS
- USD -> GOLD
- UST10Y -> GOLD
- VIX -> GOLD
