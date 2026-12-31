# Negative: critique and revised graph

## Summary

The Affirmative's graph has one structural error that causes most of its other problems: it puts AI_CAPEX_DOUBT after the default. Investor doubt about AI spending is what closes funding to GPU-cloud companies, so it has to come before the default. Moving it upstream changes five things:

- It gives Nebius a way to lose funding while general credit markets are open. The Affirmative's graph has no such route.
- It supplies the missing common cause of NBIS_DEF and PEER_FUND.
- It replaces AI_DEMAND -> MKT_DERISK with a chain through belief.
- It removes NBIS_DEF -> AI_CAPEX_DOUBT, which would now close a cycle.
- It makes PEER_FUND, not AI_CAPEX_DOUBT, the route from the default into share prices.

My graph has 19 edges, against the Affirmative's 20.

## What I accept

- No direct edge NBIS_DEF -> MKT_REACTION. The facts cited support this. MKT_REACTION is also defined only after a Nebius default, so that edge would carry nothing the query can use.
- MKT_DERISK -> MKT_REACTION as the edge for the state the market was already in.
- No edge between PUB_CREDIT and PRIV_CREDIT.
- NBIS_FUND -> NBIS_DEF, NBIS_REV -> NBIS_DEF, AI_DEMAND -> NBIS_REV, AI_DEMAND -> CRWV_DEF, PEER_FUND -> CRWV_DEF, CRWV_DEF -> MKT_REACTION.

## Critique

### 1. AI_CAPEX_DOUBT is on the wrong side of the default (principle 2, temporal order)

The Affirmative treats doubt as something the default creates. Three facts in the inputs point the other way.

- **Nebius holds $7.4 billion of cash.** A default is the end of a process that takes quarters, in which funding has to fail first. Each funding source fails when its provider doubts the build-out: buyers of convertible notes need to believe in the shares, asset-backed lenders in the value of GPU collateral, and customers who prepay in their own need for capacity. Doubt is therefore a cause of NBIS_FUND.
- **Past defaulters' sectors barely moved after the filing.** Relative to the S&P 500 the average was -1.3 points, in a range from -20 to +10. If defaults usually created the doubt, the sector would fall after the filing. This is consistent with doubt being priced before the filing. The sample is nine cases and the range is wide, so this is supporting evidence, not proof.
- **On ordinary days information runs from the sector to Nebius.** Nebius's shares are moved by the semiconductor index, and no link was found from Nebius to anything broad. This is ordinary-day evidence and a default is not an ordinary day, but it gives no support to Nebius news leading sector belief.

Doubt does deepen after a default. One yes/no node cannot sit on both sides, so the question is which role the graph needs more. The next point answers it.

### 2. The graph has no route for sector-specific loss of funding (principle 5, omitted pathway)

In the Affirmative's graph NBIS_FUND can fail for three reasons only: PUB_CREDIT, PRIV_CREDIT or NBIS_REV. The first two are market-wide and are both children of MKT_DERISK. The third is Nebius's realised revenue.

The missing case is the usual one: Nebius's contracted revenue is on plan, general credit markets are open, and lenders still will not finance $40 to 45 billion of 2027 spending because they doubt the sector. The inputs say all nine comparable defaults happened with public credit functioning and none during a market-wide freeze.

This changes the answer. When the network is conditioned on NBIS_DEF = yes, the Affirmative's graph must explain the default by a market-wide freeze or by a Nebius-only revenue miss. The first raises the probability of MKT_DERISK, a parent of MKT_REACTION, so the graph overstates the severe outcome relative to a history in which 0 of 9 cases had a freeze.

### 3. NBIS_DEF -> PEER_FUND is confounded (principle 1)

Here X1 is NBIS_DEF, X2 is PEER_FUND and the missing X3 is AI_CAPEX_DOUBT. The lenders who stop funding Nebius are the same lenders who fund its peers, and they act on the same view of the sector.

The Affirmative controls for general credit conditions (its edges 11 and 12) but not for sector doubt. With general markets open, the only way PEER_FUND can become yes in its graph is through the Nebius default. Every peer funding stop in the historically normal regime is then credited to contagion from Nebius.

I keep NBIS_DEF -> PEER_FUND, because a default does reveal recovery values on GPU collateral. I add AI_CAPEX_DOUBT -> PEER_FUND so the edge carries only its own effect.

### 4. NBIS_REV -> NBIS_FUND is largely a shared-cause link (principle 1)

Funding is raised against forward contracts and expected demand, while NBIS_REV is realised revenue against plan. Both follow from AI_DEMAND: one directly, the other through what investors believe. Once AI_CAPEX_DOUBT is a parent of NBIS_FUND, most of this link is explained. The company-specific part (Nebius's own execution failures) still reaches the default through NBIS_REV -> NBIS_DEF.

This is the edge I give up under the three-parent limit. The cost is in the last section.

### 5. AI_DEMAND -> MKT_DERISK skips the mediator (principle 5)

Markets sell on what investors believe, not on demand they have not yet observed. The chain is AI_DEMAND -> AI_CAPEX_DOUBT -> MKT_DERISK. The Affirmative could not draw it because its AI_CAPEX_DOUBT sits downstream of the default. It named this as the edge it held least firmly.

### 6. The contagion route is too slow for the measurement window (principle 2)

MKT_REACTION is measured over 21 trading days. The Affirmative's only contagion route into credit is NBIS_DEF -> PEER_FUND -> CRWV_DEF -> MKT_REACTION. A funding stop takes months to become a missed payment. A CoreWeave default inside the window is far more likely to come from shared causes than from the Nebius default.

Two consequences follow. CRWV_DEF needs strong common-cause parents. And PEER_FUND needs its own edge to MKT_REACTION, because lenders shutting out a whole sector is visible inside 21 days (pulled deals, falling peer bonds) and is what reprices AI-exposed shares.

### 7. MKT_DERISK must be fixed as a pre-default state

MKT_DERISK ("a broad sell-off in shares and credit") and the severe state of MKT_REACTION describe nearly the same thing. The edge between them is valid only if MKT_DERISK is the state before the default. The Affirmative says so in its stage table. The Judge should make that reading binding, otherwise the edge is a definition and not a cause.

## Revised graph, edge by edge

**Background**

1. AI_DEMAND -> AI_CAPEX_DOUBT. A demand shortfall is the main reason investors come to doubt the spending plans. Doubt from other sources (cost of capital, financing structures) is left to the probability table.
2. AI_CAPEX_DOUBT -> MKT_DERISK. AI spending carries a large share of index earnings (the named customers and supplier are Microsoft, Meta and NVIDIA), so doubt about it can trigger a broad sell-off. Other causes of MKT_DERISK are left to its table. The reverse direction (a sell-off raising the cost of capital and so creating doubt) also exists. I choose this direction because it is the one specific to the question.
3. MKT_DERISK -> PUB_CREDIT. As in the Affirmative's graph.
4. MKT_DERISK -> PRIV_CREDIT. As in the Affirmative's graph.

**Nebius's path to default**

5. AI_DEMAND -> NBIS_REV. As in the Affirmative's graph.
6. AI_CAPEX_DOUBT -> NBIS_FUND. The sector-specific route from critique 2: funding closes to Nebius while general markets are open.
7. PUB_CREDIT -> NBIS_FUND. Most of the debt is convertible notes.
8. PRIV_CREDIT -> NBIS_FUND. The asset-backed and secured facilities.
9. NBIS_FUND -> NBIS_DEF. As in the Affirmative's graph.
10. NBIS_REV -> NBIS_DEF. Debt service and facility terms. This is also the route for Nebius-only trouble.

**Consequences**

11. NBIS_DEF -> PEER_FUND. The default reveals recovery values and makes lenders re-underwrite similar borrowers.
12. AI_CAPEX_DOUBT -> PEER_FUND. The common cause from critique 3.
13. PRIV_CREDIT -> PEER_FUND. The lenders named in the node (private credit and asset-backed lenders) are this group.
14. PEER_FUND -> CRWV_DEF. As in the Affirmative's graph.
15. AI_DEMAND -> CRWV_DEF. CoreWeave's revenue depends on the same demand.
16. PUB_CREDIT -> CRWV_DEF. The Affirmative's own premise is that CoreWeave has rated high-yield bonds. That is not in the inputs file, and I accept it. A shut public market blocks CoreWeave's refinancing directly. This keeps the effect of public credit on peers after PEER_FUND reached three parents.
17. MKT_DERISK -> MKT_REACTION. The state the market was already in.
18. PEER_FUND -> MKT_REACTION. The contagion that is visible inside the window, and the route into shares.
19. CRWV_DEF -> MKT_REACTION. A second and larger default, and the route into lower-rated credit.

## Checks

- All eleven nodes appear.
- Parent counts: AI_DEMAND 0, AI_CAPEX_DOUBT 1, NBIS_REV 1, MKT_DERISK 1, PUB_CREDIT 1, PRIV_CREDIT 1, NBIS_FUND 3, NBIS_DEF 2, PEER_FUND 3, CRWV_DEF 3, MKT_REACTION 3. None exceeds three.
- MKT_REACTION has no outgoing edge.
- Acyclic: every edge runs forward in the order AI_DEMAND, AI_CAPEX_DOUBT, NBIS_REV, MKT_DERISK, PUB_CREDIT, PRIV_CREDIT, NBIS_FUND, NBIS_DEF, PEER_FUND, CRWV_DEF, MKT_REACTION.

## What my graph gives up

- **A Nebius-only revenue miss no longer lowers funding directly.** If Nebius alone lost a major contract, my graph raises the default probability through NBIS_REV -> NBIS_DEF but does not make funding harder. If the Judge ranks this above the sector-specific route, the swap is to replace AI_CAPEX_DOUBT -> NBIS_FUND with NBIS_REV -> NBIS_FUND. Critiques 2 and 3 would then stand unanswered.
- **Doubt that the default itself creates has no node.** It is carried by PEER_FUND, which is lenders acting on that doubt. A fall in AI shares after the default with no peer funding stop can only come from the MKT_REACTION table.
- **PUB_CREDIT no longer feeds PEER_FUND.** Its effect on peers passes only through CoreWeave (edge 16).

## The graph

- AI_DEMAND -> AI_CAPEX_DOUBT
- AI_CAPEX_DOUBT -> MKT_DERISK
- MKT_DERISK -> PUB_CREDIT
- MKT_DERISK -> PRIV_CREDIT
- AI_DEMAND -> NBIS_REV
- AI_CAPEX_DOUBT -> NBIS_FUND
- PUB_CREDIT -> NBIS_FUND
- PRIV_CREDIT -> NBIS_FUND
- NBIS_FUND -> NBIS_DEF
- NBIS_REV -> NBIS_DEF
- NBIS_DEF -> PEER_FUND
- AI_CAPEX_DOUBT -> PEER_FUND
- PRIV_CREDIT -> PEER_FUND
- PEER_FUND -> CRWV_DEF
- AI_DEMAND -> CRWV_DEF
- PUB_CREDIT -> CRWV_DEF
- MKT_DERISK -> MKT_REACTION
- PEER_FUND -> MKT_REACTION
- CRWV_DEF -> MKT_REACTION
