# Judge: evaluation and final graph

## Verdict

The Negative's graph G_N is the more plausible causal structure. I select it unchanged.

The deciding point is the position of AI_CAPEX_DOUBT. The Affirmative's graph G_A places it after the default, yet its own rationale for one of its edges describes doubt that exists without a default. G_N places it before the default, which is consistent with the facts and gives the graph a route it otherwise lacks. G_N has three real costs, which I list below. None of them outweighs this point.

## Validity checks on both graphs

I checked both graphs against the task constraints myself.

| Check | G_A | G_N |
|---|---|---|
| All eleven nodes present, exact names | Yes | Yes |
| Edges | 20 | 19 |
| Most parents on one node | 3 (NBIS_FUND, PEER_FUND, AI_CAPEX_DOUBT, MKT_REACTION) | 3 (NBIS_FUND, PEER_FUND, CRWV_DEF, MKT_REACTION) |
| MKT_REACTION has no outgoing edge | Yes | Yes |
| Acyclic | Yes, the stated order holds | Yes, the stated order holds |

Both graphs are valid. The choice rests on causal reasoning and fit to the facts.

## Points the two debaters agree on

I accept these as settled, because both argue for them and the facts support them.

- **No edge NBIS_DEF -> MKT_REACTION.** No link was found from Nebius's share price to broad markets on ordinary days, the reaction was contained in 5 of 9 comparable cases, and no average move could be told apart from an ordinary month.
- **MKT_DERISK -> MKT_REACTION**, as the state the market was already in.
- **No edge between PUB_CREDIT and PRIV_CREDIT.** They share a cause, and the direct effect has no clear sign.
- The edges AI_DEMAND -> NBIS_REV, NBIS_FUND -> NBIS_DEF, NBIS_REV -> NBIS_DEF, NBIS_DEF -> PEER_FUND, PEER_FUND -> CRWV_DEF, AI_DEMAND -> CRWV_DEF and CRWV_DEF -> MKT_REACTION.

## The disputed points

### 1. Where AI_CAPEX_DOUBT sits: Negative wins

G_A is inconsistent with itself here. It places AI_CAPEX_DOUBT in the stage after the default, and then justifies AI_DEMAND -> AI_CAPEX_DOUBT by saying weak demand makes investors doubt the plans "with or without a default". Doubt that arises without a default arises before it. Once that is granted, the doubt must be able to affect Nebius's funding, and in G_A it cannot, because the node is downstream of NBIS_DEF.

The Negative's three pieces of evidence are of uneven strength.

- **Funding has to fail before a default.** This is the strongest. Nebius plans $40 to 45 billion of 2027 spending and expects prepayments and asset-backed financing to cover 75 to 85% of it. Each source depends on what its provider believes about the build-out. This is a sound mechanism for AI_CAPEX_DOUBT -> NBIS_FUND.
- **Past defaulters' sectors barely moved after the filing** (-1.3 points on average, range -20 to +10). This is consistent with doubt being priced earlier, but nine cases with that range prove little. The Negative says so. I treat it as weak support.
- **Ordinary-day data run from the sector to Nebius.** This says nothing about a default day. I give it little weight, as the Negative also concedes.

One yes/no node cannot sit on both sides of the default. The first point is enough to place it before.

### 2. A route for sector-specific loss of funding: Negative wins, but overstates the case

The Negative says G_A can explain a default only by a market-wide freeze or a Nebius-only revenue miss. That is not accurate. In G_A, NBIS_REV is a child of AI_DEMAND, so a sector demand shortfall can cause the default with credit markets open.

The valid part of the critique is narrower. G_A has no route by which lenders refuse to fund Nebius on forward-looking doubt while realised revenue is on plan and general credit is open. All nine comparable defaults happened with public credit functioning, so this is the regime the history describes, and the graph should represent it. G_N does.

The Negative's claim that G_A overstates the severe outcome is not established. How far conditioning on the default raises MKT_DERISK depends on the probability tables, and G_N also links the default to MKT_DERISK, through AI_CAPEX_DOUBT. I do not rely on this claim.

### 3. Confounding of NBIS_DEF -> PEER_FUND: Negative wins

This is a correct use of principle 1. The lenders who fund Nebius also fund its peers and act on the same view of the sector. G_A controls for general credit conditions but not for that view. With general credit open, PEER_FUND in G_A can become yes only through the Nebius default, so every peer funding stop in the historically normal regime would be credited to contagion. AI_CAPEX_DOUBT -> PEER_FUND removes this.

### 4. Dropping NBIS_REV -> NBIS_FUND: Affirmative has the better argument on this edge alone

The facts support the edge directly: customer prepayments are a named funding source, and they depend on contracts and revenue. The Negative's reply, that the link is largely a shared cause, is only partly right. A Nebius-only revenue miss would also cut its funding.

G_N loses this edge to the three-parent limit. I accept the loss for two reasons. A Nebius-only miss still reaches the default through NBIS_REV -> NBIS_DEF. And the question conditions on the default having happened, so what matters most is what follows it, and the sector-doubt parent does more work there (points 2 and 3) than this edge would.

I considered the swap the Negative offers (NBIS_REV -> NBIS_FUND in place of AI_CAPEX_DOUBT -> NBIS_FUND) and reject it. It would remove the sector-specific funding route again.

### 5. AI_DEMAND -> MKT_DERISK or a chain through doubt: Negative wins

Principle 5 favours the chain AI_DEMAND -> AI_CAPEX_DOUBT -> MKT_DERISK. Markets sell on belief. The Affirmative named its direct edge as the one it held least firmly. The reverse direction (a sell-off creating doubt) also exists, as the Negative admits. One direction must be chosen in a DAG, and this one is the more relevant to the question.

### 6. Speed of contagion inside 21 trading days: Negative wins

MKT_REACTION is measured over 21 trading days. In G_A the only route from the default into credit is NBIS_DEF -> PEER_FUND -> CRWV_DEF, and a funding stop rarely becomes a missed payment within a month. G_N's edge PEER_FUND -> MKT_REACTION carries the part of contagion that is visible inside the window.

### 7. Doubt created by the default itself: a cost of G_N

G_A's edge NBIS_DEF -> AI_CAPEX_DOUBT -> MKT_REACTION describes a real effect: a default is news. G_N has no node for it. A fall in AI shares after the default with no peer funding stop can come only from the MKT_REACTION table. The Negative discloses this. I accept it, because the facts give this route little support: the defaulter's sector moved -1.3 points on average relative to the S&P 500, and nothing ran from Nebius to broad markets on ordinary days.

### 8. PUB_CREDIT no longer feeds PEER_FUND: a cost of G_N

In G_N a shut public market reaches peers in general only through Nebius's own default. That leaves part of the confounding the Negative criticised in G_A. The damage is limited, because PUB_CREDIT and PRIV_CREDIT share the parent MKT_DERISK, and PRIV_CREDIT is still a parent of PEER_FUND. Sector doubt is the more important common cause to keep, since public credit was open in all nine past cases.

## Statements not supported by the inputs

Both debaters use claims that are not in the metadata. I could not check them, and the next stage should not treat them as established.

- "CoreWeave has rated high-yield bonds" and "CoreWeave has the same funding model with more debt" (Affirmative; the first is accepted by the Negative). The inputs say only that CoreWeave is the other large listed GPU-cloud company. The edges CRWV_DEF -> MKT_REACTION and PUB_CREDIT -> CRWV_DEF both rest on this. I keep them because both debaters accept the premise, but it needs checking.
- "AI spending carries a large share of index earnings" (both). The inputs name Microsoft, Meta and NVIDIA as customers and supplier and say nothing about index weights.
- The $775 million and $3.5 billion facilities "come from" private credit lenders (Affirmative). The inputs do not name the lenders.

## Rulings on how the nodes are read

These readings are binding for the stages that follow, so that every edge runs forward in time.

- **AI_CAPEX_DOUBT, MKT_DERISK, PUB_CREDIT, PRIV_CREDIT, AI_DEMAND, NBIS_REV and NBIS_FUND** are conditions before the default.
- **MKT_DERISK** is the state of markets before the default only. As the Negative points out, it would otherwise overlap with the severe state of MKT_REACTION, and the edge between them would be a definition.
- **PEER_FUND** is the state of peer funding in the window after the default. It may already be yes when the default happens, through its parents AI_CAPEX_DOUBT and PRIV_CREDIT.
- **CRWV_DEF** is a CoreWeave default by the end of the 21-day window. A CoreWeave default that comes before Nebius's is a case neither graph represents.

## The final graph, edge by edge

| Edge | Why it is causal |
|---|---|
| AI_DEMAND -> AI_CAPEX_DOUBT | A demand shortfall is the main reason investors come to doubt the spending plans |
| AI_CAPEX_DOUBT -> MKT_DERISK | Doubt about AI spending can trigger a broad sell-off. Other causes of a sell-off go in the node's table |
| MKT_DERISK -> PUB_CREDIT | New high-yield and convertible issues stop when investors cut risk |
| MKT_DERISK -> PRIV_CREDIT | Private and asset-backed lenders lose risk appetite in the same sell-off |
| AI_DEMAND -> NBIS_REV | Nebius sells AI computing, so sector demand drives its revenue |
| AI_CAPEX_DOUBT -> NBIS_FUND | Lenders and customers who doubt the build-out will not fund it, even with general credit open |
| PUB_CREDIT -> NBIS_FUND | Most of Nebius's debt is convertible notes |
| PRIV_CREDIT -> NBIS_FUND | Nebius uses asset-backed and secured facilities |
| NBIS_FUND -> NBIS_DEF | Cash of $7.4 billion is about one quarter of capital spending |
| NBIS_REV -> NBIS_DEF | Interest of $112.5 million a quarter against $50.4 million of operating income. Also the route for Nebius-only trouble |
| NBIS_DEF -> PEER_FUND | A default reveals recovery values on GPU collateral, and lenders re-underwrite similar borrowers |
| AI_CAPEX_DOUBT -> PEER_FUND | The common cause of Nebius's and its peers' funding trouble |
| PRIV_CREDIT -> PEER_FUND | A general pullback by these lenders hits peers whatever happens to Nebius |
| PEER_FUND -> CRWV_DEF | CoreWeave is the largest peer. Slow relative to the 21-day window, so its table should be weak |
| AI_DEMAND -> CRWV_DEF | CoreWeave's revenue depends on the same demand. This is the common cause behind the co-movement of the two shares |
| PUB_CREDIT -> CRWV_DEF | A shut public market blocks CoreWeave's refinancing. Rests on the unchecked premise above |
| MKT_DERISK -> MKT_REACTION | A market already cutting risk reacts more, and stress persists from month to month |
| PEER_FUND -> MKT_REACTION | Lenders shutting out a sector is visible inside 21 days and reprices AI-exposed shares |
| CRWV_DEF -> MKT_REACTION | A second and larger default turns one event into a sector failure |

#answer# (AI_DEMAND -> AI_CAPEX_DOUBT), (AI_CAPEX_DOUBT -> MKT_DERISK), (MKT_DERISK -> PUB_CREDIT), (MKT_DERISK -> PRIV_CREDIT), (AI_DEMAND -> NBIS_REV), (AI_CAPEX_DOUBT -> NBIS_FUND), (PUB_CREDIT -> NBIS_FUND), (PRIV_CREDIT -> NBIS_FUND), (NBIS_FUND -> NBIS_DEF), (NBIS_REV -> NBIS_DEF), (NBIS_DEF -> PEER_FUND), (AI_CAPEX_DOUBT -> PEER_FUND), (PRIV_CREDIT -> PEER_FUND), (PEER_FUND -> CRWV_DEF), (AI_DEMAND -> CRWV_DEF), (PUB_CREDIT -> CRWV_DEF), (MKT_DERISK -> MKT_REACTION), (PEER_FUND -> MKT_REACTION), (CRWV_DEF -> MKT_REACTION) #answer#
