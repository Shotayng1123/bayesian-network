# Causal Judge: evaluation and decision

## Decision

I select the Negative Debater's graph G_N (23 edges) as the more plausible causal structure.

The Negative wins three of its four objections clearly and the fourth in part. The Affirmative's graph G_A is a valid DAG and most of it survives: 17 of its 20 edges are carried into G_N unchanged.

## What I could and could not check

- I read the node list, the metadata, the five sample rows and the two replies. I did not see the causal metadata (CMD) itself; I rely on the Affirmative's description of it, as the Negative did.
- I had five rows, not the 430. I could not run the four conditional-independence tests the Negative proposes. Five rows cannot decide any edge, and I use them only to check that neither side misquoted them.
- All 14 variables are same-day changes. The data carry no lead-lag information, so principle 2 (temporal order) can only be applied through mechanism: how a variable is constructed, and where news is priced first. Both debaters say this and I agree.

## Structural checks

| Check | G_A | G_N |
|---|---|---|
| All 14 nodes appear | yes | yes |
| Edge count as stated | 20, correct | 23, correct |
| Acyclic (I checked every edge against the stated ordering) | yes | yes |
| Roots | BRENT, UST2Y | BRENT, UST2Y |

The Negative's accounting is also correct: 2 edges reversed, 1 removed, 4 added, 17 unchanged.

I verified the Negative's table of testable differences against both graphs. All four rows are correctly derived:

- In G_A, NVDA has one parent (NASDAQ) and no children, so G_A implies NVDA is independent of every other variable once NASDAQ is known.
- In G_A, HY's parents are SP500 and VIX and UST2Y is not a descendant of HY, so G_A implies HY and UST2Y are independent given SP500 and VIX.
- In G_N, GOLD's parents are USD and VIX and SOX is not a descendant of GOLD, so G_N implies GOLD and SOX are independent given USD and VIX.

## Rulings on the four disputed points

| # | Dispute | G_A | G_N | Ruling |
|---|---|---|---|---|
| 1 | Position of NVIDIA | NASDAQ -> NVDA only; NVDA causes nothing | SP500 -> NVDA, NVDA -> SOX, NVDA -> NASDAQ | Negative |
| 2 | Direction between the two neoclouds | NBIS -> CRWV | CRWV -> NBIS | Negative |
| 3 | Treasury parent for the high-yield fund | none | UST2Y -> HY | Negative |
| 4 | Gold's link to risk assets | SOX -> GOLD | VIX -> GOLD | Negative in part |

### 1. NVIDIA

G_A implies that, once the Nasdaq Composite is known, NVIDIA's daily move carries no further information about the semiconductor index. NVIDIA's share price is an input to the SOX calculation, so this cannot hold by construction. It is the least credible implication in either graph.

The Affirmative's defence has two parts.

- *Statistical.* The CMD has no SOX–NVDA or SP500–NVDA edge, so NASDAQ must screen NVDA off; if NVDA were a cause of NASDAQ, conditioning on NASDAQ would create dependence. The logic is valid if the algorithm's missing edges are reliable. The Negative's reply is that SOX, NASDAQ and SP500 are close to collinear, which is where independence tests lose power, and that the Affirmative itself overrode the same algorithm in the same block (it added SP500 -> SOX because the CMD's result "cannot be right"). I accept the reply. The Affirmative cannot treat the algorithm's missing edges as unreliable for SP500–SOX and decisive for SOX–NVDA.
- *Mechanism.* Price discovery happens in index futures and baskets. The Negative points out that the variable is the Nasdaq Composite, not the Nasdaq-100 that the futures track. I give this point less weight than the Negative does: Nasdaq-100 members make up most of the Composite's value, so the two series are nearly the same readout. The point that survives is the simpler one. The Affirmative orients SP500 -> VIX and UST -> IG by mechanical construction, and the Composite is likewise a number computed from its constituents, of which NVIDIA is the largest.

The Negative's ordering (broad market, then the AI-hardware source, then the sector index, then the composite as a sink) follows principle 2 better and removes the implausible independence claims.

One inconsistency remains in G_N and the Negative states it openly: NVIDIA is also a large S&P 500 constituent, yet the edge is SP500 -> NVDA. Both debaters use SP500 as the readout of market-wide news, and without that convention rate news could not reach the AI shares. I accept it as a modelling convention, not as a finding.

The sample rows show SOX moving about 5% on two days when NVDA is almost flat (2026-05-26 and 2026-07-28). The Negative quotes these correctly and does not claim NVIDIA explains SOX. G_N keeps SP500 -> SOX, so this is consistent.

### 2. NBIS and CRWV

The Negative's equivalence argument is correct. In G_A the two neoclouds share their only other parent (SOX), so reversing the edge between them gives a graph with identical statistical implications. The same holds in G_N. The direction is therefore decided by domain reasoning alone, and no test on the 430 rows can change that.

On domain reasoning, the Affirmative calls this its weakest orientation and keeps it only because the CMD had it. The Negative gives a reason: CoreWeave is the larger and more closely followed company, and the Affirmative's own rule is that influence runs from the larger price to the smaller one. CRWV -> NBIS is the better-argued direction.

Both debaters say the read-across runs both ways in reality. I agree, and I record this as a low-confidence orientation in the winning graph.

### 3. Treasury parent for HY

The Affirmative writes that a credit fund's price is built from Treasury yields plus a spread, gives IG two Treasury parents, and gives HY none. That is inconsistent. In G_A, rates reach HY only through UST10Y -> SP500 -> HY, and the Affirmative says the sign of the first of those edges changes with the regime.

The Negative's explanation of why the algorithm found no link is sound causal reasoning: on days when yields rise on good growth news, spreads narrow, and the two effects offset in a high-yield fund. Two paths that cancel produce near-zero correlation, which a constraint-based algorithm reads as independence. Once SP500 and VIX carry the spread component, the bond-arithmetic component remains. Choosing UST2Y over UST10Y on the grounds of the fund's short duration is reasonable.

This is the Negative's strongest addition. It is also directly testable (HY and UST2Y given SP500 and VIX, expected sign negative).

### 4. Gold

The Affirmative states that it sees no mechanism for SOX -> GOLD and names an unobserved risk-appetite factor as the likelier cause. Principle 1 then requires the edge to come from the best readout of that factor. The Negative's two criticisms hold: G_A implies that moving chip shares would move gold, and because SOX sits below SP500, the edge passes chip-specific news into gold.

The removal is justified. The replacement is less secure:

- By the Affirmative's account, the algorithm found a SOX–GOLD dependence that survived conditioning. Neither reply reports that it found a VIX–GOLD dependence. So G_N swaps an edge with statistical support and no mechanism for one with a mechanism and no reported statistical support.
- The Negative concedes that the sign of VIX -> GOLD varies, and the sample rows agree (VIX up and gold up on 2026-01-20; VIX down and gold up on 2025-11-10).

I rule for the Negative because an edge its own author says has no mechanism should not stand, and because the Negative supplies a test and a fallback (restore a risk-appetite edge from SP500 if GOLD and SOX remain dependent given USD and VIX). VIX -> GOLD is the edge in the winning graph I hold with least confidence.

## Points not in dispute

Both debaters agree on the following, and I find the shared reasoning acceptable:

- Breaking the USD/UST2Y cycle as UST2Y -> USD.
- Reversing the CMD to BRENT -> UST10Y. Both acknowledge the alternative that growth news drives both, and no growth variable is in V.
- UST10Y -> SP500 as a knowledge-based edge with a regime-dependent sign.
- Adding SP500 -> SOX, SP500 -> HY, VIX -> HY and SOX -> CRWV.
- Leaving out CRWV -> HY and the direct NVDA -> NBIS, NVDA -> CRWV and Treasury -> GOLD edges.

## The winning graph, edge by edge

| Edge | Why it is causal in this direction |
|---|---|
| UST2Y -> UST10Y | The 2-year yield reflects the expected policy-rate path, which is a component of the 10-year yield. |
| BRENT -> UST10Y | Oil is set mainly outside the Treasury market and moves inflation expectations, a component of the long yield. |
| UST2Y -> USD | Short-rate differentials attract or repel capital into dollars within the day. |
| UST10Y -> SP500 | The long yield is the discount rate for equities and the main carrier of macro news in V. Sign varies by regime. |
| SP500 -> VIX | The VIX is computed from S&P 500 option prices. |
| SP500 -> NVDA | Market-wide news is priced into NVIDIA as into any large share. |
| NVDA -> SOX | NVIDIA is a SOX constituent and the main source of AI-hardware news. |
| SP500 -> SOX | The other chip makers load on the broad market directly. |
| SP500 -> NASDAQ | The composite contains the broad market. |
| SOX -> NASDAQ | The composite has a heavy semiconductor weight. |
| NVDA -> NASDAQ | NVIDIA is the composite's largest constituent. |
| VIX -> NASDAQ | When implied volatility rises, investors cut high-beta holdings first. |
| SOX -> CRWV | CoreWeave is a leveraged claim on AI-hardware demand. |
| SOX -> NBIS | The same for Nebius, which is too small to move SOX. |
| CRWV -> NBIS | News on the larger neocloud is read across to the smaller. Low confidence in the direction. |
| SP500 -> HY | A fall in equity value lowers the value of weak issuers' debt. |
| VIX -> HY | Higher volatility widens high-yield spreads. |
| UST2Y -> HY | Bond arithmetic for a short-duration bond fund. |
| HY -> IG | Investment-grade spreads follow the same credit factor with smaller amplitude. |
| UST2Y -> IG | Bond arithmetic, curve-shape effect. |
| UST10Y -> IG | Bond arithmetic, main duration effect. |
| USD -> GOLD | Gold is priced in dollars. |
| VIX -> GOLD | Gold is held as a hedge, so demand shifts with the price of protection. Lowest confidence. |

## Reservations about the winning graph

These do not change the decision. They should be carried forward with the graph.

1. **VIX -> GOLD is unverified.** It should be tested on the 430 rows as the Negative proposes. If GOLD and SOX remain dependent given USD and VIX, the edge is not sufficient.
2. **CRWV -> NBIS cannot be confirmed by data.** The two directions are statistically equivalent in both graphs.
3. **SP500 -> NVDA is a convention.** Some real influence runs from NVIDIA to the S&P 500, and a DAG permits one direction.
4. **Several edges rest on domain knowledge that the algorithm did not detect:** UST10Y -> SP500, UST2Y -> HY, SP500 -> NVDA, NVDA -> SOX. The first three of the Negative's four tests would show whether the 430 rows support them.
5. **Nebius transmits nothing in this graph.** NBIS is a sink: it receives shocks from SOX and from CRWV and has no child. Neither graph contains a path from either neocloud to SP500, NASDAQ, credit or Treasury yields, and both debaters agree that ordinary trading-day data do not support one. Any effect of a neocloud failure on the broad market would be an assumption added from outside this structure, not something this graph shows.

#answer# (UST2Y -> UST10Y), (BRENT -> UST10Y), (UST2Y -> USD), (UST10Y -> SP500), (SP500 -> VIX), (SP500 -> NVDA), (NVDA -> SOX), (SP500 -> SOX), (SP500 -> NASDAQ), (SOX -> NASDAQ), (NVDA -> NASDAQ), (VIX -> NASDAQ), (SOX -> CRWV), (SOX -> NBIS), (CRWV -> NBIS), (SP500 -> HY), (VIX -> HY), (UST2Y -> HY), (HY -> IG), (UST2Y -> IG), (UST10Y -> IG), (USD -> GOLD), (VIX -> GOLD) #answer#
