# Causal Judge: evaluation and final graph

## Verdict

The Negative Debater's graph G_N is the more plausible causal structure. I select it unchanged.

The two graphs agree on 19 edges, including the whole of the structure that leads to the default. They differ only in how sector demand reaches private lenders and in how the consequences of the default are ordered. On each of the three points of difference G_N is at least as well supported as G_A, and on two of them it is clearly better.

## Formal checks

I checked both graphs against the task constraints myself and did not rely on the debaters' own checks.

| Check | G_A | G_N |
|---|---|---|
| Edges | 21 | 22 |
| All eleven nodes present, exact names | yes | yes |
| Largest number of parents | 3 (NBIS_FUND, PEER_FUND, AI_CAPEX_DOUBT, MKT_REACTION) | 3 (PRIV_CREDIT, NBIS_FUND, AI_CAPEX_DOUBT, PEER_FUND, MKT_REACTION) |
| MKT_REACTION has no outgoing edge | yes | yes |
| Acyclic | yes | yes |

An ordering in which every edge of G_N points forward: AI_DEMAND, MKT_DERISK, PUB_CREDIT, NBIS_REV, CRWV_DEF, PRIV_CREDIT, NBIS_FUND, NBIS_DEF, AI_CAPEX_DOUBT, PEER_FUND, MKT_REACTION. The same ordering with PEER_FUND and AI_CAPEX_DOUBT swapped works for G_A.

Both graphs are valid. The choice rests on plausibility alone.

## What the debaters agree on

Both graphs share these features, and I accept them.

- **AI_DEMAND is the single root and the common cause of NBIS_REV, CRWV_DEF and MKT_DERISK.** The ordinary-day finding supports this: Nebius's share price is moved by the semiconductor index and moves with CoreWeave's. That is the signature of a shared driver, so no edge is drawn between Nebius and CoreWeave (principle 1).
- **No direct edge NBIS_DEF -> MKT_REACTION.** No link was found from Nebius's share price to the S&P 500, the Nasdaq, credit or Treasury yields, and the market moves after the nine comparable defaults cannot be told apart from an ordinary month. The default reaches broad markets through what lenders do (PEER_FUND) and what investors conclude (AI_CAPEX_DOUBT). This follows principle 5.
- **MKT_DERISK -> MKT_REACTION.** The market's state before the default is a common cause of the default (through the credit nodes) and of the month that follows. All nine past defaults happened with public credit functioning, so this edge is what lets the graph treat a default during a freeze as a different case.
- **CRWV_DEF -> PRIV_CREDIT, not the reverse.** Both debaters admit the reverse direction is also real. Only one can be drawn, and this direction carries the channel that matters for the question (a CoreWeave default tightens Nebius's funding). I accept the choice and the cost both debaters state.

## The three points of difference

### 1. Direction of the edge between PEER_FUND and AI_CAPEX_DOUBT

G_A draws PEER_FUND -> AI_CAPEX_DOUBT. G_N reverses it.

**The Negative is right.** The deciding principle is temporal order (principle 2).

- AI_CAPEX_DOUBT is a belief held by investors. It can form on the day of the default.
- PEER_FUND is an action by lenders. It shows as deals are pulled and commitments refused over the following weeks.
- Lenders are among the investors who form the belief, and doubt about future spending and collateral value is a reason for them to stop lending.

The Affirmative's mechanism for the other direction is that a funding stop means planned spending "cannot be paid for". The node is about doubt, not about an actual cut in spending, and an actual cut would arrive after the 21-day window. The feedback the Affirmative describes is real, but it is the later, second-round effect. A DAG can hold one direction, and the first-round effect is the one to draw.

The Negative also argued that most AI infrastructure spending is funded by large technology companies from their own cash flow. That is not in the metadata (the inputs only name Microsoft and Meta as customers), and the Negative said so. I give it no weight. The temporal argument is enough without it.

### 2. AI_DEMAND -> PRIV_CREDIT

G_N adds this edge. G_A has none.

**The Negative is right, with one reservation.**

G_A asserts that PRIV_CREDIT is independent of AI_DEMAND once MKT_DERISK and CRWV_DEF are known. In words: with no broad sell-off and no CoreWeave default, a sector-wide demand shortfall tells us nothing about whether asset-backed lenders pull back. That is hard to accept. These lenders lend against GPUs and customer contracts, both of which lose value when demand falls short, and lenders usually tighten before a borrower defaults, not after. G_A therefore makes an actual CoreWeave default look more necessary than it is for sector weakness to reach Nebius's lenders.

The reservation: PRIV_CREDIT is defined as a general pullback by private credit funds and asset-backed lenders, not a pullback from this sector alone. A demand shortfall in one sector is a weaker cause of a general pullback than of a sector-specific one. This affects the strength of the edge, which the probabilities can express. It is not a reason to leave the edge out, because leaving it out asserts an independence that is less plausible than a weak dependence.

One part of the Negative's argument is weaker than presented. The Negative says the edge is needed so that AI_DEMAND reaches PEER_FUND after the default. In G_N that path already exists through AI_DEMAND -> AI_CAPEX_DOUBT -> PEER_FUND, once the edge in point 1 is reversed. The stronger justification for AI_DEMAND -> PRIV_CREDIT is the one before the default: it confounds NBIS_FUND.

### 3. Where CRWV_DEF enters the consequences

G_A draws CRWV_DEF -> PEER_FUND. G_N draws CRWV_DEF -> AI_CAPEX_DOUBT and drops the edge to PEER_FUND.

**The Negative is right.**

In G_A a CoreWeave default can raise doubt about AI spending only through PEER_FUND. PEER_FUND is yes/no, so once a Nebius default has switched it on, the graph says a second default by the other large listed GPU-cloud company adds no doubt at all. That is an implausible independence, and it sits on G_A's own route to the severe state.

G_N's cost is the mirror image: PEER_FUND is independent of CRWV_DEF once NBIS_DEF, AI_CAPEX_DOUBT and PRIV_CREDIT are known. This is much easier to accept, because a CoreWeave default still reaches PEER_FUND by two routes (through doubt and through private lenders). Two mediators leave little for a direct edge to explain. The three-parent limit forces a choice, and G_N makes the better one.

## Confounding of the default's effect

The question is what a Nebius default does to markets, so I checked that each graph represents the non-causal paths between NBIS_DEF and MKT_REACTION.

In G_N the common causes are:

- MKT_DERISK, which shuts the credit markets before the default and is a direct parent of MKT_REACTION.
- AI_DEMAND, which lowers Nebius's revenue and is a direct parent of AI_CAPEX_DOUBT and PRIV_CREDIT.
- CRWV_DEF, which tightens Nebius's funding through PRIV_CREDIT and is a direct parent of AI_CAPEX_DOUBT.
- PRIV_CREDIT, which blocks Nebius's funding and is a direct parent of PEER_FUND.

Each is drawn. G_A also draws a path for each of them, so neither graph omits a confounder outright. The difference is in the independences each graph asserts, covered in points 2 and 3.

## The winning graph, edge by edge

**Causes of the default**

- AI_DEMAND -> MKT_DERISK. AI-related companies weigh heavily in share indices, so a sector-wide demand disappointment can trigger a broad sell-off. Sell-offs for other reasons are covered by the probability when AI_DEMAND is "no".
- AI_DEMAND -> NBIS_REV. Nebius sells GPU capacity; a sector shortfall lowers its bookings and prices.
- AI_DEMAND -> CRWV_DEF. CoreWeave has the same business and exposure.
- AI_DEMAND -> PRIV_CREDIT. A demand shortfall lowers the value of GPUs and contracts as collateral, so asset-backed and private lenders tighten before any default.
- MKT_DERISK -> PUB_CREDIT. High-yield and convertible issuance shuts when investors cut risk broadly.
- MKT_DERISK -> PRIV_CREDIT. Private lenders face mark-downs and tighter bank lines in a broad sell-off and pull back.
- PUB_CREDIT -> CRWV_DEF. CoreWeave relies on repeated public issuance to refinance; a shut market is a direct route to its default.
- CRWV_DEF -> PRIV_CREDIT. The default of the largest GPU-backed borrower forces lenders to mark down that collateral and pull back.
- PUB_CREDIT -> NBIS_FUND. Nebius's debt is mostly convertible notes ($5.75 billion raised in August 2026). With that market shut it cannot refinance or add to them.
- PRIV_CREDIT -> NBIS_FUND. Nebius expects prepayments and asset-backed financing to cover 75 to 85% of 2027 capital spending of $40 to 45 billion.
- NBIS_REV -> NBIS_FUND. Asset-backed lenders lend against contracted revenue, and prepayments depend on it.
- NBIS_FUND -> NBIS_DEF. With $14.2 billion of debt, income from operations ($50.4 million) below interest expense ($112.5 million) and about $27 billion a year of capital spending, Nebius depends on outside funding.
- NBIS_REV -> NBIS_DEF. With revenue on plan, a company that cannot raise funds can cut spending and still service debt; with revenue short, it cannot.

**Consequences of the default**

- NBIS_DEF -> AI_CAPEX_DOUBT. The default of a company spending $27 billion a year on AI infrastructure is direct evidence about whether the build-out can be financed.
- AI_DEMAND -> AI_CAPEX_DOUBT. Weak demand is the fundamental reason for doubt, independent of any default. It confounds NBIS_DEF and AI_CAPEX_DOUBT.
- CRWV_DEF -> AI_CAPEX_DOUBT. The default of the other large listed GPU-cloud company is further evidence. It lets the graph separate "Nebius alone" from "both".
- AI_CAPEX_DOUBT -> PEER_FUND. Doubt forms at once; lenders act on it over the following weeks.
- NBIS_DEF -> PEER_FUND. Lenders who take losses on debt secured by GPUs and contracts reprice that collateral for every borrower of the type, whatever they think about sector spending.
- PRIV_CREDIT -> PEER_FUND. Lenders who had already pulled back before the default are not funding peers anyway. Without this edge the default would be credited with an effect of the earlier pullback.
- AI_CAPEX_DOUBT -> MKT_REACTION. The route to broad share indices: AI infrastructure spending supports the earnings of the largest index members.
- PEER_FUND -> MKT_REACTION. The route to lower-rated credit: a funding stop for a sector that borrows heavily widens spreads.
- MKT_DERISK -> MKT_REACTION. The state of markets going into the default. A default in a fragile market is amplified; one in a calm market is absorbed, as in 5 of the 9 past cases.

## Limits that remain in the winning graph

These follow from the three-parent limit or the acyclicity rule. Whoever sets the probabilities should know them.

- The feedback from a funding stop back to doubt (PEER_FUND to AI_CAPEX_DOUBT) is not drawn.
- CoreWeave's own dependence on private lenders (PRIV_CREDIT to CRWV_DEF) is not drawn. It is absorbed into AI_DEMAND -> CRWV_DEF and PUB_CREDIT -> CRWV_DEF.
- NBIS_FUND is independent of AI_DEMAND and CRWV_DEF once PUB_CREDIT, PRIV_CREDIT and NBIS_REV are known.
- AI_DEMAND -> PRIV_CREDIT should be a weak edge, because PRIV_CREDIT is defined as a general pullback and not a sector-specific one.
- The 5, 2, 2 record of past defaults informs only the rows of MKT_REACTION where MKT_DERISK is "no". All nine cases happened with public credit functioning.

## Final answer

#answer# (AI_DEMAND -> MKT_DERISK), (AI_DEMAND -> NBIS_REV), (AI_DEMAND -> CRWV_DEF), (AI_DEMAND -> PRIV_CREDIT), (MKT_DERISK -> PUB_CREDIT), (MKT_DERISK -> PRIV_CREDIT), (PUB_CREDIT -> CRWV_DEF), (CRWV_DEF -> PRIV_CREDIT), (PUB_CREDIT -> NBIS_FUND), (PRIV_CREDIT -> NBIS_FUND), (NBIS_REV -> NBIS_FUND), (NBIS_FUND -> NBIS_DEF), (NBIS_REV -> NBIS_DEF), (NBIS_DEF -> AI_CAPEX_DOUBT), (AI_DEMAND -> AI_CAPEX_DOUBT), (CRWV_DEF -> AI_CAPEX_DOUBT), (AI_CAPEX_DOUBT -> PEER_FUND), (NBIS_DEF -> PEER_FUND), (PRIV_CREDIT -> PEER_FUND), (AI_CAPEX_DOUBT -> MKT_REACTION), (PEER_FUND -> MKT_REACTION), (MKT_DERISK -> MKT_REACTION) #answer#
