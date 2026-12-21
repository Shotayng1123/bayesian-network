# Affirmative Debater: initial causal graph

## How I read the inputs

All 14 variables are same-day changes, so the data carry no lead-lag information. I apply the temporal-order principle in two ways: (a) mechanical construction (the VIX is computed from S&P 500 option prices, a credit fund's price is built from Treasury yields plus a spread), and (b) the order in which information is normally absorbed (policy-rate expectations and oil news are set largely outside the equity market; broad factors are priced before the assets that load on them).

No latent nodes are allowed, so where the real cause is an unobserved factor I use the variable in V that is its closest readout, and I say so.

The causal metadata (CMD) cannot be used as given, for three reasons:

1. It contains a cycle: USD -> UST2Y and UST2Y -> USD.
2. It leaves SP500 and SOX connected only through a collider at NASDAQ, which asserts that the S&P 500 and the semiconductor index are unrelated. Semiconductors are a large share of the S&P 500, so that cannot be right.
3. It has no edge from any equity or volatility variable into HY, although high-yield credit is the asset class most tied to equity risk.

I keep 13 of the 16 CMD edges unchanged, drop one to break the cycle, reverse one, add six, and leave out the rest of what I considered. Every departure is flagged below.

## Reasoning by block

### Rates, dollar, oil (the macro block)

- **UST2Y -> UST10Y** (CMD, kept). The 2-year yield is the market's reading of the policy-rate path. The 10-year yield is that expected path extended, plus a term premium. Policy news hits the front end and is passed along the curve.
- **BRENT -> UST10Y** (CMD had UST10Y -> BRENT; I reverse it). Oil prices are set mainly by supply decisions and geopolitics, which are outside the Treasury market. Oil then moves inflation expectations, which are a component of the nominal 10-year yield. A Treasury yield has no comparable mechanism for moving crude within a day. I acknowledge the alternative reading, that both respond to global growth news; no growth variable is in V, and oil is the more exogenous of the two.
- **UST2Y -> USD** (CMD, kept) and **USD -> UST2Y dropped**. The cycle must be broken. Short-rate differentials are the standard driver of the dollar: a higher US front-end yield attracts capital into dollars. The reverse channel (dollar -> import prices -> policy) works over months, not within a day.
- **USD -> GOLD** (CMD, kept). Gold is priced in dollars, so a stronger dollar lowers the dollar price for a given global demand. I do not add UST -> GOLD directly: the rate effect on gold already runs through UST2Y -> USD -> GOLD (principle 5), and the algorithm did not find a direct link.

### Equity indices and volatility

I use one consistent rule: an edge runs from a broader pricing factor to an asset that loads on it.

- **UST10Y -> SP500** (added; knowledge-based, not in CMD). The 10-year yield is the discount rate for equity cash flows and the main carrier of macro news among the variables in V. Without this edge the graph would claim that equities and rates are unrelated, which no one in the field would accept. I flag that its sign changes with the regime (growth news versus inflation news), which is probably why a linear algorithm did not detect it. It is the edge I hold with least statistical support.
- **SP500 -> VIX** (CMD, kept). The VIX is calculated from S&P 500 option prices, and falling index levels raise implied volatility. This is close to mechanical.
- **SP500 -> SOX** (added). This repairs problem 2. The S&P 500 is the readout of the broad market factor, and semiconductors are a high-beta sector that loads on it. What is left in SOX after that is the semiconductor / AI-hardware factor.
- **SP500 -> NASDAQ**, **SOX -> NASDAQ**, **VIX -> NASDAQ** (all CMD, kept). The Nasdaq Composite is, in effect, the broad market plus a heavy extra weight in semiconductors and technology, so it is downstream of both factors. The VIX edge is the de-risking channel: when implied volatility rises, volatility-targeting and leveraged investors cut their highest-beta holdings first, which are growth and technology shares.
- **NASDAQ -> NVDA** (CMD, kept). NVIDIA is the largest Nasdaq constituent, and the opposite direction (constituent -> index) is defensible on weights. I keep the CMD direction for two reasons. First, price discovery for large technology shares happens to a large degree in index futures and index funds, and basket trading pushes that into the constituents. Second, the CMD has no SOX–NVDA or SP500–NVDA edge, meaning NASDAQ screens NVDA off from the other indices; if NVDA were a cause of NASDAQ alongside SOX and SP500, conditioning on NASDAQ would create dependence instead of removing it. The semiconductor influence on NVDA therefore runs SOX -> NASDAQ -> NVDA, an indirect path as principle 5 prefers.

### The neoclouds

- **SOX -> NBIS** (CMD, kept). Nebius's revenue is rented GPU capacity. Its share price is a leveraged claim on AI-hardware demand, and the semiconductor index is the readout of that demand in V. Nebius is not a SOX constituent and is far too small to move it, so the reverse direction is not credible.
- **SOX -> CRWV** (added). This is principle 1 applied to the CMD edge NBIS -> CRWV: the two neoclouds share a common cause, the AI-hardware factor. CoreWeave is the larger of the two and has its own direct exposure to that factor; it is not plausible that all of it arrives through Nebius's share price. I flag that the algorithm did not need this edge.
- **NBIS -> CRWV** (CMD, kept). After the shared sector cause is accounted for, the two shares still move together on neocloud-specific news: GPU rental pricing, hyperscaler contract awards, financing terms for debt-funded data-centre build-outs. News about one company is read across to the other. The read-across runs both ways in reality and a DAG permits one direction; I keep the CMD's. This is the weakest orientation in my graph and I expect it to be contested.

I considered NVDA -> NBIS and NVDA -> CRWV (NVIDIA is supplier to both). I leave them out: the algorithm found no such adjacency, and the shared exposure is already carried by SOX and NASDAQ.

### Credit

- **SP500 -> HY** and **VIX -> HY** (both added). This repairs problem 3. In structural credit models a firm's debt is worth less when its equity value falls and when asset volatility rises. High-yield issuers are the closest to default, so the high-yield fund responds most to both.
- **HY -> IG** (CMD, kept). An investment-grade fund's price has a Treasury component and a credit-spread component. HY is the purest readout of credit-risk appetite in V, and investment-grade spreads follow the same factor with smaller amplitude.
- **UST2Y -> IG** and **UST10Y -> IG** (CMD, kept). This is bond arithmetic: when Treasury yields rise, the price of a long-duration corporate bond fund falls. The 10-year yield carries most of it; the 2-year yield adds the effect of curve shape.

I considered CRWV -> HY (CoreWeave is a high-yield issuer). I leave it out: its weight in a broad high-yield fund is very small and the algorithm found no link. If neocloud distress reaches credit markets, in this graph it would have to be argued as a separate scenario assumption, not read off this structure.

### Gold and the semiconductor index

- **SOX -> GOLD** (CMD, kept, with a caveat). I see no mechanism by which semiconductor shares move gold directly. The likelier story is a shared speculative risk-appetite factor in this period, for which SOX is the closest readout in V. I keep the edge because the algorithm found a dependence that survived conditioning and removing it would assert that gold and equities are unrelated. It is the edge whose causal reading I trust least.

## Checks

- **All 14 nodes appear.**
- **Acyclic.** Every edge runs forward in this order: BRENT, UST2Y, UST10Y, USD, SP500, VIX, SOX, NASDAQ, NVDA, NBIS, CRWV, HY, IG, GOLD.
- **Roots:** BRENT and UST2Y, the two variables set mainly outside the other markets in V.
- **A consequence worth stating openly:** NBIS has one child (CRWV) and no path to SP500, NASDAQ, HY, IG or the Treasury yields. On ordinary trading days the data and the economics agree that Nebius receives shocks from the sector and does not transmit them to the broad market.

## Proposed graph (20 edges)

- UST2Y -> UST10Y
- BRENT -> UST10Y
- UST2Y -> USD
- UST10Y -> SP500
- SP500 -> VIX
- SP500 -> SOX
- SP500 -> NASDAQ
- SOX -> NASDAQ
- VIX -> NASDAQ
- NASDAQ -> NVDA
- SOX -> NBIS
- SOX -> CRWV
- NBIS -> CRWV
- SP500 -> HY
- VIX -> HY
- HY -> IG
- UST2Y -> IG
- UST10Y -> IG
- USD -> GOLD
- SOX -> GOLD
