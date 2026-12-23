# Affirmative Debater: initial causal graph

## Reasoning

### Temporal order

The graph respects this order, and every edge runs from an earlier tier to a later one, so it has no cycle.

1. Sector fundamentals: AI_DEMAND
2. Market-wide conditions before the default: MKT_DERISK, then PUB_CREDIT
3. Company-level conditions before the default: NBIS_REV, CRWV_DEF, then PRIV_CREDIT
4. Nebius's funding: NBIS_FUND
5. The event: NBIS_DEF
6. Consequences: PEER_FUND, then AI_CAPEX_DOUBT, then MKT_REACTION

### Roots and common causes

AI_DEMAND is the only root. It is the main confounder in the graph: a sector-wide shortfall in AI computing demand lowers Nebius's revenue, weakens CoreWeave, unsettles broad markets and feeds doubt about AI capital spending. If these were linked to each other directly (for example NBIS_REV -> CRWV_DEF), the graph would mistake a shared cause for a causal link, so I route them through AI_DEMAND.

MKT_DERISK is the second common cause. It closes both credit markets before the default and it also shapes how markets behave after it. This creates a path between NBIS_DEF and MKT_REACTION that is not caused by the default (NBIS_DEF <- NBIS_FUND <- PUB_CREDIT <- MKT_DERISK -> MKT_REACTION). The past-default record says all nine comparable defaults happened while public credit was functioning, so a default during a freeze is a different case from the historical ones, and the graph must be able to separate the two.

### Edge by edge

**Causes of the default**

- AI_DEMAND -> MKT_DERISK. AI-related companies carry a large weight in share indices, so a demand disappointment across the sector is a plausible trigger for a broad sell-off. MKT_DERISK can also happen for unrelated macro reasons; that is carried by its own probability when AI_DEMAND is "no".
- AI_DEMAND -> NBIS_REV. Nebius sells GPU capacity, so a sector shortfall directly lowers its bookings and prices. Company-specific misses (late data-centre delivery, loss of a named customer such as Microsoft or Meta) are carried by the probability of NBIS_REV when AI_DEMAND is "no".
- AI_DEMAND -> CRWV_DEF. CoreWeave has the same business and the same exposure. The ordinary-day finding that the two share prices move together supports a shared driver, not a link from one to the other.
- MKT_DERISK -> PUB_CREDIT. High-yield and convertible issuance shuts when investors cut risk broadly. Derisking comes first; the closed primary market follows.
- MKT_DERISK -> PRIV_CREDIT. Private credit funds and asset-backed lenders face redemptions, mark-downs and tighter bank financing lines in a broad sell-off, and pull back.
- PUB_CREDIT -> CRWV_DEF. CoreWeave depends on repeated high-yield and convertible issuance to refinance. A shut public market is the most direct route to its default.
- CRWV_DEF -> PRIV_CREDIT. CoreWeave is the largest GPU-backed borrower. Its default forces lenders to mark down GPU collateral and data-centre loans, and they pull back from new lending. This is the "CoreWeave default leads to a funding freeze" channel. I point it at PRIV_CREDIT and not at PUB_CREDIT for two reasons: the exposure is concentrated in asset-backed and private lenders, and a single issuer's default rarely shuts the whole high-yield market (public credit was functioning around all nine past comparable defaults). The reverse direction, PRIV_CREDIT -> CRWV_DEF, would make a cycle with this edge; I judge the default-to-lenders direction the more important one to keep.
- PUB_CREDIT -> NBIS_FUND. Nebius's debt is mostly convertible notes ($5.75 billion raised in August 2026). With that market shut it cannot refinance or add to them.
- PRIV_CREDIT -> NBIS_FUND. Nebius expects asset-backed financing and customer prepayments to cover 75 to 85% of 2027 capital spending of $40 to 45 billion. A pullback by those lenders removes the largest planned source.
- NBIS_REV -> NBIS_FUND. Asset-backed lenders lend against contracted revenue, and prepayments are revenue-related. A revenue miss cuts borrowing capacity even when markets are open.
- NBIS_FUND -> NBIS_DEF. With $14.2 billion of debt, about $27 billion of capital spending a year and income from operations ($50.4 million) below interest expense ($112.5 million), Nebius depends on outside funding. Without it, cash of $7.4 billion runs down and the company moves toward a distressed exchange or a missed payment.
- NBIS_REV -> NBIS_DEF. A direct link in addition to the funding route. If revenue is on plan, a company that cannot raise funds can cut capital spending and still service its debt; if revenue is short as well, it cannot. Revenue therefore decides whether a funding failure becomes a default.

I did not add CRWV_DEF -> NBIS_DEF or MKT_DERISK -> NBIS_DEF. Neither makes Nebius miss a payment by itself; both act through funding.

**Consequences of the default**

- NBIS_DEF -> PEER_FUND. Lenders who see a GPU-cloud borrower default on debt secured by GPUs and contracts reassess the whole category and stop funding its peers.
- CRWV_DEF -> PEER_FUND. A CoreWeave default has the same effect, and is a second reason peers lose funding. It must be a parent so the graph can tell "Nebius alone failed" from "both large listed GPU-cloud companies failed".
- PRIV_CREDIT -> PEER_FUND. If private and asset-backed lenders have already pulled back in general, peers lose funding whatever happens to Nebius. Leaving this out would credit the default with an effect that the general pullback produced.
- NBIS_DEF -> AI_CAPEX_DOUBT. The default of a company spending $27 billion a year on AI infrastructure is direct evidence that the build-out is not financeable at the planned pace, and it puts NVIDIA's orders in question.
- AI_DEMAND -> AI_CAPEX_DOUBT. Weak demand is the fundamental reason to doubt future spending, independent of any default. It is a confounder of NBIS_DEF and AI_CAPEX_DOUBT.
- PEER_FUND -> AI_CAPEX_DOUBT. If lenders stop funding GPU-cloud companies, a large share of planned spending cannot be paid for. Funding is the mechanism, so the edge runs from PEER_FUND to AI_CAPEX_DOUBT and not the other way.
- AI_CAPEX_DOUBT -> MKT_REACTION. This is the route to broad share indices. Nebius is too small to move them directly, but AI infrastructure spending supports the earnings of the largest index members. Doubt about it is what turns a single default into a sharp fall in shares (the "severe" state).
- PEER_FUND -> MKT_REACTION. This is the route to lower-rated credit. A funding stop for a sector that is a heavy issuer of high-yield debt and loans widens spreads and gives lower-rated credit a bad month (the "credit stress" state).
- MKT_DERISK -> MKT_REACTION. The condition of markets going into the default. A default that lands in an already fragile market is amplified; one that lands in a calm market is absorbed, as in 5 of the 9 past cases.

I did not add a direct NBIS_DEF -> MKT_REACTION edge. On ordinary days no link was found from Nebius's share price to the S&P 500, the Nasdaq, credit or Treasury yields, and the average market move after the nine comparable defaults cannot be told apart from an ordinary month. Nebius's own losses are small next to broad markets. The default matters for markets through what it tells lenders (PEER_FUND) and investors (AI_CAPEX_DOUBT). With a limit of three parents, the two mediators and the prior market state explain MKT_REACTION better than the direct edge would.

### Checks

- All eleven nodes appear.
- Parent counts: AI_DEMAND 0; MKT_DERISK 1; PUB_CREDIT 1; NBIS_REV 1; CRWV_DEF 2; PRIV_CREDIT 2; NBIS_FUND 3; NBIS_DEF 2; PEER_FUND 3; AI_CAPEX_DOUBT 3; MKT_REACTION 3. None exceeds three.
- MKT_REACTION has no outgoing edge.
- A valid ordering with every edge pointing forward: AI_DEMAND, MKT_DERISK, PUB_CREDIT, NBIS_REV, CRWV_DEF, PRIV_CREDIT, NBIS_FUND, NBIS_DEF, PEER_FUND, AI_CAPEX_DOUBT, MKT_REACTION. The graph is a DAG.

## Graph (21 edges)

- AI_DEMAND -> MKT_DERISK
- AI_DEMAND -> NBIS_REV
- AI_DEMAND -> CRWV_DEF
- MKT_DERISK -> PUB_CREDIT
- MKT_DERISK -> PRIV_CREDIT
- PUB_CREDIT -> CRWV_DEF
- CRWV_DEF -> PRIV_CREDIT
- PUB_CREDIT -> NBIS_FUND
- PRIV_CREDIT -> NBIS_FUND
- NBIS_REV -> NBIS_FUND
- NBIS_FUND -> NBIS_DEF
- NBIS_REV -> NBIS_DEF
- NBIS_DEF -> PEER_FUND
- CRWV_DEF -> PEER_FUND
- PRIV_CREDIT -> PEER_FUND
- NBIS_DEF -> AI_CAPEX_DOUBT
- AI_DEMAND -> AI_CAPEX_DOUBT
- PEER_FUND -> AI_CAPEX_DOUBT
- AI_CAPEX_DOUBT -> MKT_REACTION
- PEER_FUND -> MKT_REACTION
- MKT_DERISK -> MKT_REACTION
