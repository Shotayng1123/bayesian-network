# Judge: evaluation and final graph

## Verdict

G_N (the Negative's graph) is the more plausible causal structure. It is G_A plus one edge, CRWV_DEF -> NBIS_DEF. The 21 shared edges are sound, and the added edge is justified on mechanism, respects every constraint, and removes an independence claim in G_A that is not credible.

## What the two graphs share and where they differ

The two graphs agree on 21 edges. They differ on one point only:

| | G_A | G_N |
|---|---|---|
| CRWV_DEF -> NBIS_DEF | absent | present |
| Edges | 21 | 22 |
| Parents of NBIS_DEF | NBIS_FUND, NBIS_REV | NBIS_FUND, NBIS_REV, CRWV_DEF |

So the decision rests on whether a CoreWeave default has a direct effect on a Nebius default once the common causes are accounted for.

## Constraint checks (done independently for both graphs)

| Check | G_A | G_N |
|---|---|---|
| All eleven nodes present, exact names | yes | yes |
| Acyclic | yes | yes |
| Maximum parents per node | 3 | 3 |
| MKT_REACTION has no outgoing edge | yes | yes |
| Every edge runs from an earlier to a later time layer | yes | yes |

Both are acyclic under the order AI_DEMAND, MKT_DERISK, PUB_CREDIT, PRIV_CREDIT, NBIS_REV, CRWV_DEF, NBIS_FUND, NBIS_DEF, AI_CAPEX_DOUBT, PEER_FUND, MKT_REACTION. In G_N the parent counts are: AI_DEMAND 0; MKT_DERISK, PUB_CREDIT, PRIV_CREDIT, NBIS_REV 1 each; CRWV_DEF, NBIS_FUND, NBIS_DEF, AI_CAPEX_DOUBT, PEER_FUND, MKT_REACTION 3 each. Neither graph breaks a constraint, so the choice is on causal merit.

## The contested edge: CRWV_DEF -> NBIS_DEF

### What G_A claims by omitting it

In G_A every path between CRWV_DEF and NBIS_DEF either runs back through AI_DEMAND, PUB_CREDIT or PRIV_CREDIT, or passes through a collider downstream (AI_CAPEX_DOUBT, PEER_FUND, MKT_REACTION). So G_A asserts that, given sector demand and the two credit markets, a CoreWeave default carries no information about a Nebius default. I checked this reading of G_A and the Negative has it right.

### Principle 1 (confounding)

The Affirmative is right that much of the association between the two companies is confounded, and right to represent it with shared parents. The Negative does not dispute this and keeps all three shared parents. The question is whether anything is left over.

The Negative's test case is decisive here: CoreWeave defaults for a reason of its own while AI demand and both credit markets are healthy. G_A says the probability of a Nebius default does not move. For two companies that borrow against the same kind of collateral from the same kinds of lender, that is not credible. A residual direct effect exists.

### The evidence the Affirmative cites against the edge

The Affirmative relies on the ordinary-day result: Nebius's share price is moved by the semiconductor index and moves with CoreWeave's. I find the Negative's rebuttal correct, for two reasons.

- The 430 days contain no default of a GPU-cloud company (the metadata found none for 2025 or 2026). Data without the event cannot show what the event does.
- The result concerns share-price co-movement. It is silent on default-to-default transmission.

I add a caution the Negative did not state: the same evidence does not support the edge either. The edge rests on mechanism, not on measurement. The one measured figure that bears on sector contagion is that the defaulter's sector index, relative to the S&P 500, moved -1.3 points on average after past comparable bankruptcies (range -20 to +10). That argues for a moderate edge, not a strong one. This is a matter for the probability table, not for the structure.

### Internal consistency of G_A

The Affirmative justifies NBIS_DEF -> PEER_FUND by saying lenders to other GPU clouds "hold the same collateral (GPUs) and the same contract types" and must mark down recoveries. The same reasoning applies when CoreWeave is the defaulter and Nebius the peer. The Affirmative also concedes in its own text that "real contagion is possible" and declines the edge only because NBIS_FUND is at three parents. That is a capacity reason, not a causal one, and NBIS_DEF has a free slot. The Negative's inconsistency charge stands.

### Principle 5 (mediation): should the edge go to NBIS_FUND instead?

This is the strongest objection to G_N, and the Negative addressed it directly. Part of the contagion does run through new funding and would ideally be drawn as CRWV_DEF -> NBIS_FUND -> NBIS_DEF. That would force PUB_CREDIT, PRIV_CREDIT or NBIS_REV off NBIS_FUND, and each is better documented in the metadata (the $5.75 billion of convertible notes, the asset-backed plan for 75 to 85% of 2027 spending, revenue-sized lending). I agree that none should be dropped.

The direct edge needs mechanisms that work with NBIS_FUND and NBIS_REV held fixed. The Negative offers three. I accept two:

- **Collateral on existing debt: accepted.** Nebius has a $3.5 billion senior secured facility and a $775 million asset-backed facility. A distressed sale or mark-down of the same GPU and contract types lowers the collateral value those existing facilities rest on.
- **Creditor behaviour: accepted.** NBIS_DEF includes a distressed exchange. Whether a company under strain negotiates an exchange or is given time depends on creditors' expectations of recovery, and a peer default resets those.
- **Customer prepayments: not accepted as a direct mechanism.** Prepayments are a funding source in Nebius's own plan, so this effect belongs to NBIS_FUND. It does not support a direct edge.

Two valid direct mechanisms are enough. The edge is not a shortcut around a missing mediator.

### Principle 2 (temporal order)

Both debaters place CRWV_DEF before the Nebius default, and the Negative tested and accepted that placement. Under it, CRWV_DEF -> NBIS_DEF runs forward in time. The reverse direction (Nebius's default causing CoreWeave's) is excluded by the same layering both sides use and by the horizon: a funding stop does not become a default within 21 trading days.

### A point neither debater raised

A rival's failure could also help Nebius: customers and pricing power may move to the survivor. This affects the size and possibly the sign of the effect, not whether the edge exists. In a sector financed by the same lenders against the same collateral, the adverse credit effect is the more plausible net result. It is a second reason to set the edge at moderate strength.

### Relevance to the question

The network will be read with NBIS_DEF set to "yes". With the edge, observing a Nebius default raises the probability that CoreWeave had already defaulted by more than the common causes alone imply, and CRWV_DEF feeds AI_CAPEX_DOUBT. The two-default case is the one most likely to move broad markets, so the omission in G_A matters for the outcome, in the direction of understating it. How much depends on the probability tables.

## The shared 21 edges

I reviewed each and found none that should be removed or reversed. Brief rationale, by group:

- **AI_DEMAND -> MKT_DERISK.** A sector-wide demand shortfall is a plausible trigger of broad de-risking. MKT_DERISK can still arise for unrelated reasons through its probability table.
- **MKT_DERISK -> PUB_CREDIT, MKT_DERISK -> PRIV_CREDIT.** A broad sell-off shuts the high-yield and convertible window and makes private lenders conserve capital. No edge between the two credit nodes is correct: the common parent explains their co-movement, and a direct link has no settled sign.
- **AI_DEMAND -> NBIS_REV.** Nebius sells AI computing; it already guides to the low end of $3.0 to 3.4 billion.
- **PUB_CREDIT, PRIV_CREDIT, NBIS_REV -> NBIS_FUND.** Each matches a funding source named in the metadata.
- **AI_DEMAND, PUB_CREDIT, PRIV_CREDIT -> CRWV_DEF.** The same forces act on a company with the same business model.
- **NBIS_FUND -> NBIS_DEF.** Cash of $7.4 billion is about one quarter of capital spending ($7.3 billion), against $14.2 billion of debt.
- **NBIS_REV -> NBIS_DEF.** Kept, on the Negative's rationale (see below).
- **AI_DEMAND, NBIS_DEF, CRWV_DEF -> AI_CAPEX_DOUBT.** AI_DEMAND is a necessary parent: without it the graph would credit the default with doubt that weak demand had already created.
- **NBIS_DEF, PRIV_CREDIT, AI_CAPEX_DOUBT -> PEER_FUND.** PRIV_CREDIT correctly confounds the default and peer funding. The direction AI_CAPEX_DOUBT -> PEER_FUND is right: expectations reprice within days and lending decisions follow.
- **MKT_DERISK, AI_CAPEX_DOUBT, PEER_FUND -> MKT_REACTION.** MKT_DERISK confounds the default and the reaction and must be a parent of the outcome. All nine past bankruptcies happened with credit markets functioning, so a default into a de-risking market is the case the history does not cover.
- **No NBIS_DEF -> MKT_REACTION.** Correct. The default is the premise of the outcome node, and no link was measured from Nebius to the S&P 500, the Nasdaq, credit or Treasury yields.

## Factual accuracy of the arguments

**Affirmative**

- "Interest expense ($112.5 million a quarter) already exceeds income from operations ($50.4 million)." The numbers are right; the inference is wrong. The Negative's correction holds: income from operations is after depreciation, a non-cash charge. Adjusted EBITDA of $465.8 million covers the quarter's interest about 4.1 times (465.8 / 112.5 = 4.14), with $7.4 billion of cash. A revenue miss alone does not cause a missed payment.
- "Can breach covenants on the secured facility." The metadata gives no covenant terms. Unsupported.
- CoreWeave "refinanced through high-yield bonds and private asset-backed facilities". The metadata describes CoreWeave only as the other large listed GPU-cloud company. Plausible, but not from the metadata.
- AI-linked companies "carry a large share of equity index weight and of recent credit issuance". Not in the metadata. The edge it supports is still reasonable.

**Negative**

- All Nebius figures quoted match the metadata ($3.5 billion and $775 million facilities, $14.2 billion of mostly convertible debt, EBITDA and interest).
- "Overlapping customers." The metadata names Microsoft and Meta for Nebius and says nothing about CoreWeave's customers. Unsupported. I did not rely on it.
- "Customers that prepay are less willing to do so" is a funding effect, as noted above.

On accuracy the Negative is the stronger side. Its one factual correction is right and material to the rationale of a kept edge; its own unsupported points are not load-bearing.

## The corrected rationale for NBIS_REV -> NBIS_DEF

Both keep the edge. I adopt the Negative's explanation: revenue decides whether a company that cannot raise funding can cut spending and live on operating cash flow. NBIS_REV changes what a funding failure leads to. It is not an independent route to a missed payment. Whoever sets the probabilities should treat it that way: a revenue miss with funding available should carry little default risk.

## Remaining weaknesses in the winning graph

1. **PEER_FUND has no PUB_CREDIT parent.** The Negative named this and could not fix it under the three-parent limit. PUB_CREDIT and PRIV_CREDIT share the parent MKT_DERISK, so the error is small. I agree that NBIS_DEF, PRIV_CREDIT and AI_CAPEX_DOUBT each matter more.
2. **CRWV_DEF -> NBIS_DEF absorbs a funding-mediated effect.** The part of the contagion that really runs through NBIS_FUND is carried by the direct edge. The table for NBIS_DEF should reflect that.
3. **Strength of the new edge.** No comparable GPU-cloud default exists to measure it, the rival's failure has an offsetting benefit, and the historical sector-relative move averaged only -1.3 points. Moderate strength is the defensible setting.

None of these favours G_A, which shares the first weakness and replaces the other two with a zero effect that is less plausible than a moderate one.

## Decision

G_N wins. Final graph: 22 edges, eleven nodes, at most three parents per node, acyclic, MKT_REACTION a sink.

#answer# (AI_DEMAND -> MKT_DERISK), (MKT_DERISK -> PUB_CREDIT), (MKT_DERISK -> PRIV_CREDIT), (AI_DEMAND -> NBIS_REV), (AI_DEMAND -> CRWV_DEF), (PUB_CREDIT -> CRWV_DEF), (PRIV_CREDIT -> CRWV_DEF), (PUB_CREDIT -> NBIS_FUND), (PRIV_CREDIT -> NBIS_FUND), (NBIS_REV -> NBIS_FUND), (NBIS_FUND -> NBIS_DEF), (NBIS_REV -> NBIS_DEF), (CRWV_DEF -> NBIS_DEF), (AI_DEMAND -> AI_CAPEX_DOUBT), (NBIS_DEF -> AI_CAPEX_DOUBT), (CRWV_DEF -> AI_CAPEX_DOUBT), (NBIS_DEF -> PEER_FUND), (PRIV_CREDIT -> PEER_FUND), (AI_CAPEX_DOUBT -> PEER_FUND), (MKT_DERISK -> MKT_REACTION), (AI_CAPEX_DOUBT -> MKT_REACTION), (PEER_FUND -> MKT_REACTION) #answer#
