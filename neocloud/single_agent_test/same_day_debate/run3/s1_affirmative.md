# Affirmative: initial causal graph

## Approach

I order the eleven nodes in time and then link only adjacent mechanisms, so that every long-range association runs through a named mediator.

| Layer | Nodes | When |
|---|---|---|
| 1. Sector and market background | AI_DEMAND, MKT_DERISK | Before the default |
| 2. Funding channels | PUB_CREDIT, PRIV_CREDIT | Before the default |
| 3. Company conditions | NBIS_REV, CRWV_DEF, NBIS_FUND | Before the default |
| 4. The event | NBIS_DEF | The default |
| 5. Transmission | AI_CAPEX_DOUBT, PEER_FUND | After the default |
| 6. Outcome | MKT_REACTION | 21 trading days after |

One topological order is: AI_DEMAND, MKT_DERISK, PUB_CREDIT, PRIV_CREDIT, NBIS_REV, CRWV_DEF, NBIS_FUND, NBIS_DEF, AI_CAPEX_DOUBT, PEER_FUND, MKT_REACTION. Every edge below points forward in that order, so the graph is acyclic.

## Edges and rationale

### Layer 1 to 2: background conditions

**AI_DEMAND -> MKT_DERISK.** AI-linked companies carry a large share of equity index weight and of recent credit issuance. A sector-wide demand shortfall hits semiconductors and the large technology companies, not just the GPU clouds, and so can start a broad cut in risk. MKT_DERISK can also arise for unrelated macro reasons; that is the "no" row of its table, not a missing parent.

**MKT_DERISK -> PUB_CREDIT** and **MKT_DERISK -> PRIV_CREDIT.** A broad sell-off in shares and credit is what shuts the high-yield and convertible window, and it is also what makes private funds and asset-backed lenders conserve capital. I put no edge between PUB_CREDIT and PRIV_CREDIT: they move together because of the common parent (principle 1), and the direct link has no settled sign, since private lenders sometimes step in when public markets close.

### Layer 2 to 3: company conditions

**AI_DEMAND -> NBIS_REV.** Nebius sells AI computing. Sector demand below expectations is the main reason its revenue would miss plan (it is already guiding to the low end of $3.0 to 3.4 billion).

**PUB_CREDIT -> NBIS_FUND.** Nebius's debt is mostly convertible notes ($5.75 billion raised in August 2026). A shut convertible and high-yield market removes its largest proven source.

**PRIV_CREDIT -> NBIS_FUND.** The plan relies on asset-backed financing and prepayments for 75 to 85% of 2027 capital spending of $40 to 45 billion. If asset-backed lenders pull back, that part of the plan fails.

**NBIS_REV -> NBIS_FUND.** Asset-backed loans are sized on contracted revenue and GPU utilisation, and prepayments are revenue-linked by definition. A revenue miss cuts both, and also lowers the share price that makes convertibles saleable. This is a company-specific path that works even with open markets.

**AI_DEMAND -> CRWV_DEF, PUB_CREDIT -> CRWV_DEF, PRIV_CREDIT -> CRWV_DEF.** CoreWeave has the same business model: debt-funded GPU capacity sold to a few large buyers, refinanced through high-yield bonds and private asset-backed facilities. The same three forces that threaten Nebius threaten it.

I deliberately draw **no edge between CRWV_DEF and NBIS_FUND or NBIS_DEF**. The ordinary-day evidence says Nebius's share price "moves with" CoreWeave's and is "moved by" the semiconductor index: a co-movement with a common driver, not a directed link. That is the signature of confounding, and the graph represents it as shared parents (AI_DEMAND, PUB_CREDIT, PRIV_CREDIT). A CoreWeave default still reaches the outcome, through AI_CAPEX_DOUBT below.

### Layer 3 to 4: the default

**NBIS_FUND -> NBIS_DEF.** The main path. Cash is $7.4 billion against quarterly capital spending of about $7.3 billion and $14.2 billion of debt. Without new funding, committed spending and maturities cannot both be met.

**NBIS_REV -> NBIS_DEF.** A direct path that does not pass through funding: interest expense ($112.5 million a quarter) already exceeds income from operations ($50.4 million). A revenue shortfall weakens debt service and can breach covenants on the secured facility even if no new money is sought.

AI_DEMAND, MKT_DERISK, PUB_CREDIT and PRIV_CREDIT have no direct edge to NBIS_DEF. Their effect is fully carried by NBIS_REV and NBIS_FUND (principle 5).

### Layer 4 to 5: transmission after the default

**NBIS_DEF -> AI_CAPEX_DOUBT.** A default by a company guiding to $40 to 45 billion of capital spending is direct evidence that the planned pace cannot be financed, and it removes a large NVIDIA order book.

**CRWV_DEF -> AI_CAPEX_DOUBT.** If the other large listed GPU cloud has also failed, the Nebius default reads as a pattern, not a one-off, and doubt is far more likely.

**AI_DEMAND -> AI_CAPEX_DOUBT.** Weak demand is the fundamental reason to doubt the spending, with or without any default. Without this edge the graph would wrongly credit the default with doubt that was already forming.

**NBIS_DEF -> PEER_FUND.** Lenders to other GPU clouds hold the same collateral (GPUs) and the same contract types. A default forces them to mark down recoveries and stop new commitments.

**PRIV_CREDIT -> PEER_FUND.** If private and asset-backed lenders were already pulling back before the default, peers lose funding regardless of what the default reveals. This is the confounder of the NBIS_DEF and PEER_FUND association, since PRIV_CREDIT also causes NBIS_DEF through NBIS_FUND.

**AI_CAPEX_DOUBT -> PEER_FUND.** Lenders stop when they no longer believe the capacity will be filled. Belief changes within days; lending decisions follow. I choose this direction over the reverse because, inside a 21-day window, repricing of expectations precedes withdrawn commitments. It also carries the effect of CRWV_DEF on peers without a fourth parent.

### Layer 5 to 6: the outcome

**AI_CAPEX_DOUBT -> MKT_REACTION.** This is the channel from a single small company to broad markets. Nebius itself has no measured link to the S&P 500, Nasdaq, credit or Treasury yields; the semiconductor index and the large technology companies do. Only if doubt spreads to the whole AI build-out does the reaction leave "contained".

**PEER_FUND -> MKT_REACTION.** This is the credit channel: a funding stop for a whole sub-sector produces forced selling and spread widening in lower-rated credit, which is exactly what the "credit stress" state measures.

**MKT_DERISK -> MKT_REACTION.** The state of markets going in. In all nine past comparable bankruptcies credit markets were functioning beforehand, and five of nine were contained. A default that lands in an already de-risking market is the case history does not cover and the one most likely to be severe. It also confounds the default and the reaction (MKT_DERISK causes NBIS_DEF through the credit nodes), so it must be a parent of the outcome.

There is no direct NBIS_DEF -> MKT_REACTION edge. MKT_REACTION is defined as what happens after a Nebius default, so the default is its premise, and the evidence shows no direct link from Nebius to broad markets. Its whole effect runs through AI_CAPEX_DOUBT and PEER_FUND. MKT_REACTION has no outgoing edge.

## Checks

- All eleven nodes appear.
- Parent counts: AI_DEMAND 0; MKT_DERISK 1; PUB_CREDIT 1; PRIV_CREDIT 1; NBIS_REV 1; CRWV_DEF 3; NBIS_FUND 3; NBIS_DEF 2; AI_CAPEX_DOUBT 3; PEER_FUND 3; MKT_REACTION 3. None exceeds three.
- Acyclic: every edge runs forward in the order given above.
- MKT_REACTION has no children.

## Points I expect to be contested

1. **CRWV_DEF as a pre-default condition.** It could instead be a consequence of the Nebius default. I place it before because a funding stop takes longer than a month to become a default, and the horizon after the event is 21 trading days.
2. **No CRWV_DEF -> NBIS_FUND edge.** Real contagion is possible. NBIS_FUND is already at three parents, and I judge the three it has to be stronger and to explain most of the co-movement.
3. **AI_DEMAND -> MKT_DERISK.** If the Negative holds that broad de-risking is purely macro, this edge can be dropped and the graph has two independent roots; nothing else changes.
4. **Direction between AI_CAPEX_DOUBT and PEER_FUND.** Reversing it is coherent, but then CRWV_DEF must be re-attached and a parent limit is hit.

## Graph

- AI_DEMAND -> MKT_DERISK
- MKT_DERISK -> PUB_CREDIT
- MKT_DERISK -> PRIV_CREDIT
- AI_DEMAND -> NBIS_REV
- AI_DEMAND -> CRWV_DEF
- PUB_CREDIT -> CRWV_DEF
- PRIV_CREDIT -> CRWV_DEF
- PUB_CREDIT -> NBIS_FUND
- PRIV_CREDIT -> NBIS_FUND
- NBIS_REV -> NBIS_FUND
- NBIS_FUND -> NBIS_DEF
- NBIS_REV -> NBIS_DEF
- AI_DEMAND -> AI_CAPEX_DOUBT
- NBIS_DEF -> AI_CAPEX_DOUBT
- CRWV_DEF -> AI_CAPEX_DOUBT
- NBIS_DEF -> PEER_FUND
- PRIV_CREDIT -> PEER_FUND
- AI_CAPEX_DOUBT -> PEER_FUND
- MKT_DERISK -> MKT_REACTION
- AI_CAPEX_DOUBT -> MKT_REACTION
- PEER_FUND -> MKT_REACTION
