# Negative: critique and revised graph

## Summary

The Affirmative's graph has one structural flaw: it lets a default spread from Nebius to its peers but not from CoreWeave to Nebius. I add one edge, CRWV_DEF -> NBIS_DEF, to fix it, and keep the other 21 edges.

I also correct the reasoning behind one edge I keep (NBIS_REV -> NBIS_DEF) and name one weakness I could not fix under the three-parent limit.

## Flaw 1: contagion runs one way only (omitted edge)

The Affirmative places CRWV_DEF before the Nebius default, then gives it no path to NBIS_FUND or NBIS_DEF. Its graph therefore claims that, once sector demand and the two credit markets are known, a CoreWeave default tells us nothing about Nebius.

**The claim fails a simple test.** Suppose CoreWeave defaults for a reason of its own (a lost contract, a covenant breach) while AI demand and both credit markets are healthy. In the Affirmative's graph the probability of a Nebius default does not move at all. That is not credible for two companies with the same collateral, the same lender types and overlapping customers.

**The Affirmative's own argument supports the edge.** It justifies NBIS_DEF -> PEER_FUND by saying lenders "hold the same collateral (GPUs) and the same contract types" and that a default "forces them to mark down recoveries". The same mechanism applies when CoreWeave is the one that defaults and Nebius is the peer. Accepting it in one direction and refusing it in the other is inconsistent.

**The evidence cited against the edge does not bear on it.** The Affirmative reads the ordinary-day result (Nebius's share price "moves with" CoreWeave's) as proof of pure confounding. That result comes from 430 ordinary days in which no GPU-cloud company defaulted; the metadata says none was found for 2025 or 2026. It cannot show what a default would do. The common causes are real and stay in my graph (AI_DEMAND, PUB_CREDIT, PRIV_CREDIT); the new edge is the contagion that remains after them.

**The parent limit does not block it.** The Affirmative concedes that "real contagion is possible" and declines the edge only because NBIS_FUND already has three parents. NBIS_DEF has two, so there is a free slot.

**Why the edge goes to NBIS_DEF and not NBIS_FUND.** I considered the mediated form CRWV_DEF -> NBIS_FUND -> NBIS_DEF (principle 5). It would require removing PUB_CREDIT, PRIV_CREDIT or NBIS_REV from NBIS_FUND, and each of those is a stronger and better-documented parent. A direct edge to NBIS_DEF is justified by mechanisms that act on Nebius's existing debt, not on new funding:

- **Collateral.** Nebius has a $3.5 billion senior secured facility and a $775 million asset-backed facility. A CoreWeave default puts the same GPUs and contract types through a distressed sale or mark-down, which cuts the collateral value those facilities rest on.
- **Creditor behaviour.** NBIS_DEF includes a distressed exchange. Holders of $14.2 billion of mostly convertible notes are less willing to wait, and a negotiated exchange is more likely, once the sector's other large company has set a precedent for losses.
- **Counterparties.** Customers that prepay are less willing to do so after a peer has failed.

These decide whether a company under funding strain shrinks and survives or defaults. So CoreWeave's default changes the outcome even with NBIS_FUND and NBIS_REV held fixed.

**Why it matters for the question.** The network will be read with NBIS_DEF set to "yes". With the new edge, observing a Nebius default raises the probability that CoreWeave defaulted first by more than common causes alone would. CRWV_DEF feeds AI_CAPEX_DOUBT, so the Affirmative's graph understates the two-default case, which is the one most likely to move broad markets.

## Flaw 2: wrong rationale for NBIS_REV -> NBIS_DEF (edge kept)

The Affirmative says interest expense ($112.5 million) "already exceeds income from operations" ($50.4 million), so a revenue miss alone weakens debt service. That comparison misleads. Income from operations is after depreciation, which is not a cash cost. Adjusted EBITDA of $465.8 million covers the quarter's interest about 4.1 times, and cash is $7.4 billion. A revenue shortfall alone does not cause a missed payment.

The edge is still right, for a different reason. If Nebius cannot raise funding, it defaults or survives depending on whether it can cut spending and live on operating cash flow. Revenue on plan makes that possible; a shortfall does not. NBIS_REV therefore changes what a funding failure leads to, and belongs as a parent of NBIS_DEF alongside NBIS_FUND.

## Weakness I leave in place

PEER_FUND has no PUB_CREDIT parent, although the Affirmative itself says CoreWeave refinances through high-yield bonds. The graph thus claims that a shut bond market adds nothing about peer funding once private credit, the default and investor doubt are known. Fixing it would mean removing NBIS_DEF, PRIV_CREDIT or AI_CAPEX_DOUBT from PEER_FUND, and each matters more. PUB_CREDIT and PRIV_CREDIT share the parent MKT_DERISK, so the error is small.

## What I accept, having tested it

- **Time layering.** CRWV_DEF before the default, PEER_FUND and AI_CAPEX_DOUBT after. A funding stop does not become a default within 21 trading days.
- **AI_DEMAND -> MKT_DERISK.** The Affirmative offered to drop it. I keep it: a sector-wide shortfall in AI demand is a plausible trigger of broad de-risking, and AI_CAPEX_DOUBT cannot carry that effect because it sits after the default.
- **AI_CAPEX_DOUBT -> PEER_FUND.** I tested the reverse. It would let CRWV_DEF act on PEER_FUND directly, but AI_DEMAND would then reach peer funding only through actual defaults, which is worse.
- **No NBIS_DEF -> MKT_REACTION edge.** The default is the premise of the outcome node, and the measured evidence shows no direct link from Nebius to broad markets.
- **No edge between PUB_CREDIT and PRIV_CREDIT.** The common parent explains their co-movement.

## Edge rationale for the revised graph

| Edge | Reason |
|---|---|
| AI_DEMAND -> MKT_DERISK | Sector-wide demand shortfall hits a large part of equity and credit markets |
| MKT_DERISK -> PUB_CREDIT | A broad sell-off shuts the high-yield and convertible window |
| MKT_DERISK -> PRIV_CREDIT | The same sell-off makes private and asset-backed lenders conserve capital |
| AI_DEMAND -> NBIS_REV | Nebius sells AI computing |
| AI_DEMAND -> CRWV_DEF | Same business model, same demand |
| PUB_CREDIT -> CRWV_DEF | CoreWeave refinances through high-yield bonds |
| PRIV_CREDIT -> CRWV_DEF | CoreWeave relies on private asset-backed facilities |
| PUB_CREDIT -> NBIS_FUND | Nebius's debt is mostly convertible notes |
| PRIV_CREDIT -> NBIS_FUND | Asset-backed financing is planned to cover much of 2027 spending |
| NBIS_REV -> NBIS_FUND | Asset-backed loans and prepayments are sized on revenue |
| NBIS_FUND -> NBIS_DEF | Cash of $7.4 billion roughly equals one quarter of capital spending |
| NBIS_REV -> NBIS_DEF | Decides whether Nebius can shrink and survive a funding failure |
| **CRWV_DEF -> NBIS_DEF** | **New. Contagion through collateral values, creditor behaviour and counterparties** |
| AI_DEMAND -> AI_CAPEX_DOUBT | Weak demand creates doubt with or without a default |
| NBIS_DEF -> AI_CAPEX_DOUBT | A default shows the planned pace cannot be financed |
| CRWV_DEF -> AI_CAPEX_DOUBT | Two defaults read as a pattern |
| NBIS_DEF -> PEER_FUND | Lenders to peers hold the same collateral and mark it down |
| PRIV_CREDIT -> PEER_FUND | Lenders already pulling back stop funding peers regardless |
| AI_CAPEX_DOUBT -> PEER_FUND | Lenders stop when they no longer believe capacity will be filled |
| MKT_DERISK -> MKT_REACTION | The state of markets going into the default |
| AI_CAPEX_DOUBT -> MKT_REACTION | The channel from one company to the whole AI build-out and so to broad markets |
| PEER_FUND -> MKT_REACTION | The credit channel: a funding stop for a sub-sector widens lower-rated spreads |

## Checks

- All eleven nodes appear, by their exact names.
- Parent counts: AI_DEMAND 0; MKT_DERISK 1; PUB_CREDIT 1; PRIV_CREDIT 1; NBIS_REV 1; CRWV_DEF 3; NBIS_FUND 3; NBIS_DEF 3; AI_CAPEX_DOUBT 3; PEER_FUND 3; MKT_REACTION 3. None exceeds three.
- Acyclic: every edge points forward in the order AI_DEMAND, MKT_DERISK, PUB_CREDIT, PRIV_CREDIT, NBIS_REV, CRWV_DEF, NBIS_FUND, NBIS_DEF, AI_CAPEX_DOUBT, PEER_FUND, MKT_REACTION.
- MKT_REACTION has no outgoing edge.
- 22 edges: the Affirmative's 21 plus CRWV_DEF -> NBIS_DEF.

## Revised graph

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
- CRWV_DEF -> NBIS_DEF
- AI_DEMAND -> AI_CAPEX_DOUBT
- NBIS_DEF -> AI_CAPEX_DOUBT
- CRWV_DEF -> AI_CAPEX_DOUBT
- NBIS_DEF -> PEER_FUND
- PRIV_CREDIT -> PEER_FUND
- AI_CAPEX_DOUBT -> PEER_FUND
- MKT_DERISK -> MKT_REACTION
- AI_CAPEX_DOUBT -> MKT_REACTION
- PEER_FUND -> MKT_REACTION
