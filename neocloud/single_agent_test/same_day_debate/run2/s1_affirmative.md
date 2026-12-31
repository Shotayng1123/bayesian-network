# Affirmative: initial causal graph

## How I read the nodes

The inputs say causes arise before the default and consequences after it. I place each node in one of three stages, and every edge runs forward in this order.

| Stage | Nodes |
|---|---|
| Background conditions (before the default) | AI_DEMAND, MKT_DERISK, PUB_CREDIT, PRIV_CREDIT |
| Nebius's own path to default | NBIS_REV, NBIS_FUND, NBIS_DEF |
| Consequences (after the default) | PEER_FUND, CRWV_DEF, AI_CAPEX_DOUBT, MKT_REACTION |

Two nodes could sit on either side of the default, so I state my choice.

- **AI_CAPEX_DOUBT** is placed after the default. The fundamental condition before the default is AI_DEMAND (what demand actually is). AI_CAPEX_DOUBT is what investors come to believe, and a default of a large GPU-cloud company is the kind of news that changes that belief.
- **CRWV_DEF** is placed after the default. PEER_FUND is defined as lenders stopping funding to *other* GPU-cloud companies, and CoreWeave is the largest of those, so the natural order is NBIS_DEF, then PEER_FUND, then CRWV_DEF. CoreWeave's link to Nebius through shared causes is kept by a separate edge from AI_DEMAND.

## The main argument: the default does not move broad markets by itself

The facts point one way on this.

- On ordinary days no link was found from Nebius's share price to the S&P 500, the Nasdaq, credit or Treasury yields.
- In 5 of 9 comparable bankruptcies the market reaction was contained, and no average move could be told apart from an ordinary month.
- Nebius has about $14.2 billion of debt, mostly convertible notes and unrated. That is small next to the lower-rated credit market, and most of it is not in the high-yield indices that define MKT_REACTION.

So I give NBIS_DEF no direct edge to MKT_REACTION. The default reaches broad markets only through three things: what it tells investors about AI spending (AI_CAPEX_DOUBT), whether it spreads to a second and larger borrower (PEER_FUND, then CRWV_DEF), and the state the market was already in (MKT_DERISK). This follows principle 5: A -> B -> C explains the link better than A -> C.

It also handles the confounder in principle 1. A default that happens because credit markets froze looks very different from one that happens because of Nebius's own shortfall. MKT_DERISK causes the default (through funding) and also shapes the reaction, so it must be a parent of MKT_REACTION. None of the nine past cases happened during a market-wide funding freeze, so this is the regime the history cannot speak to, and the graph must keep it separate.

## Edge by edge

**Background conditions**

1. AI_DEMAND -> MKT_DERISK. AI spending carries a large share of index earnings and capital spending (Nebius's named customers and supplier are Microsoft, Meta and NVIDIA). A sector-wide demand shortfall is a plausible trigger for a broad sell-off. MKT_DERISK also has causes outside this graph (rates, macro), which its probability table absorbs. This is the edge I hold least firmly.
2. MKT_DERISK -> PUB_CREDIT. When investors cut risk everywhere, new issues of high-yield bonds and convertible notes are the first thing to stop.
3. MKT_DERISK -> PRIV_CREDIT. Private credit funds and asset-backed lenders face the same loss of risk appetite, plus redemptions and tighter bank financing lines.

I do not add PUB_CREDIT -> PRIV_CREDIT. The two share a cause (MKT_DERISK), and the direct effect has no clear sign: when public markets shut, private lenders sometimes step in and sometimes retreat.

**Nebius's path to default**

4. AI_DEMAND -> NBIS_REV. Nebius sells AI computing. Sector demand is the main driver of its revenue, with company-specific misses left to the probability table.
5. NBIS_REV -> NBIS_FUND. The plan relies on customer prepayments and asset-backed financing for 75 to 85% of 2027 capital spending. Both depend on signed contracts and revenue, so a revenue shortfall cuts funding directly. This is why I do not link AI_DEMAND to NBIS_FUND: the effect passes through NBIS_REV.
6. PUB_CREDIT -> NBIS_FUND. Most of Nebius's debt is convertible notes ($5.75 billion raised in August 2026). If that market is shut, the largest source is gone.
7. PRIV_CREDIT -> NBIS_FUND. The $775 million asset-backed facility and the $3.5 billion secured facility come from this group of lenders.
8. NBIS_FUND -> NBIS_DEF. Capital spending guidance is about $27 billion for 2026 and $40 to 45 billion for 2027 against $7.4 billion of cash. Without new funding, cash covers about one quarter of spending.
9. NBIS_REV -> NBIS_DEF. Interest expense rose from $14.7 million to $112.5 million a quarter, and income from operations is $50.4 million. A revenue shortfall weakens debt service and can breach terms of the secured facility even when funding markets are open.

MKT_DERISK has no direct edge to NBIS_DEF. A sell-off cannot make Nebius miss a payment except by closing its funding, which edges 2, 3, 6 and 7 already carry.

**Consequences**

10. NBIS_DEF -> PEER_FUND. Lenders to the sector mark down GPU collateral and contract quality after a peer defaults, and stop new lending to similar companies.
11. PUB_CREDIT -> PEER_FUND. If public credit is shut to lower-rated borrowers, it is shut to the peers as well, whatever happens to Nebius.
12. PRIV_CREDIT -> PEER_FUND. Same reasoning for private and asset-backed lenders. Edges 11 and 12 make credit conditions a common cause of NBIS_DEF and PEER_FUND, so the graph does not credit the default with an effect that belongs to the credit freeze.
13. PEER_FUND -> CRWV_DEF. CoreWeave has the same funding model with more debt. If lenders stop, it faces the same gap.
14. AI_DEMAND -> CRWV_DEF. CoreWeave's revenue depends on the same demand. This edge is the common cause behind the observed co-movement of the two share prices, which the data show without showing a direction.
15. NBIS_DEF -> AI_CAPEX_DOUBT. A default by a company planning $40 to 45 billion of spending is direct evidence that the planned pace is not being financed.
16. PEER_FUND -> AI_CAPEX_DOUBT. If peers cannot fund their build-outs, planned spending cannot happen. This is a mechanical link, stronger than the signal in edge 15.
17. AI_DEMAND -> AI_CAPEX_DOUBT. Weak demand makes investors doubt the spending plans with or without a default. Without this edge the graph would wrongly attribute that doubt to the default.
18. AI_CAPEX_DOUBT -> MKT_REACTION. This is the route into shares: doubt about AI spending reprices the large companies that dominate the indices. In past cases the defaulter's sector moved between -20 and +10 points relative to the S&P 500, so the signal is sometimes large and sometimes absent.
19. CRWV_DEF -> MKT_REACTION. This is the route into lower-rated credit. A second default, by a larger issuer with rated high-yield bonds, hits the credit indices directly and turns a single event into a sector failure.
20. MKT_DERISK -> MKT_REACTION. A market already cutting risk is fragile, and stress persists from one month to the next. This is the confounder edge explained above.

PEER_FUND has no direct edge to MKT_REACTION. Its effect passes through CRWV_DEF and AI_CAPEX_DOUBT.

## Checks

- All eleven nodes appear.
- Parent counts: MKT_DERISK 1, PUB_CREDIT 1, PRIV_CREDIT 1, NBIS_REV 1, NBIS_FUND 3, NBIS_DEF 2, PEER_FUND 3, CRWV_DEF 2, AI_CAPEX_DOUBT 3, MKT_REACTION 3, AI_DEMAND 0. None exceeds three.
- MKT_REACTION has no outgoing edge.
- Acyclic: every edge runs forward in the order AI_DEMAND, MKT_DERISK, PUB_CREDIT, PRIV_CREDIT, NBIS_REV, NBIS_FUND, NBIS_DEF, PEER_FUND, CRWV_DEF, AI_CAPEX_DOUBT, MKT_REACTION.

## Where the graph is most open to challenge

- Edge 1 (AI_DEMAND -> MKT_DERISK): MKT_DERISK could instead be an independent root.
- The placement of CRWV_DEF after the default. If CoreWeave were to default first, edge 13 would run the wrong way for that scenario.
- The absence of NBIS_DEF -> MKT_REACTION. It rests on the facts cited above, and adding it would mean removing one of the three current parents.

## The graph

- AI_DEMAND -> MKT_DERISK
- MKT_DERISK -> PUB_CREDIT
- MKT_DERISK -> PRIV_CREDIT
- AI_DEMAND -> NBIS_REV
- NBIS_REV -> NBIS_FUND
- PUB_CREDIT -> NBIS_FUND
- PRIV_CREDIT -> NBIS_FUND
- NBIS_FUND -> NBIS_DEF
- NBIS_REV -> NBIS_DEF
- NBIS_DEF -> PEER_FUND
- PUB_CREDIT -> PEER_FUND
- PRIV_CREDIT -> PEER_FUND
- PEER_FUND -> CRWV_DEF
- AI_DEMAND -> CRWV_DEF
- NBIS_DEF -> AI_CAPEX_DOUBT
- PEER_FUND -> AI_CAPEX_DOUBT
- AI_DEMAND -> AI_CAPEX_DOUBT
- AI_CAPEX_DOUBT -> MKT_REACTION
- CRWV_DEF -> MKT_REACTION
- MKT_DERISK -> MKT_REACTION
