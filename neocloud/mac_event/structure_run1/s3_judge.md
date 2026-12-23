# Stage 3: Causal Judge, evaluation and final graph

## Verdict

I select the Negative Debater's graph G_N.

Both graphs satisfy the formal constraints. They share 19 of 22 edges and the same skeleton, which I accept: funding is the gate into the default, the default reaches broad markets through PEER_FUND and AI_CAPEX_DOUBT, and the prior market state is a common cause of the default and the reaction. The decision rests on the four edges where they differ. On all four the Negative has the better argument, though two of its arguments are weaker than it presents them, and I say where.

## Formal checks (both graphs)

| Check | G_A | G_N |
|---|---|---|
| All eleven nodes present, exact names | yes | yes |
| Most parents on any node | 3 | 3 |
| MKT_REACTION has no outgoing link | yes | yes |
| Acyclic | yes | yes |
| Edges | 22 | 22 |

I verified both against the order AI_DEMAND, MKT_DERISK, NBIS_REV, CRWV_DEF, PUB_CREDIT, PRIV_CREDIT, NBIS_FUND, NBIS_DEF, PEER_FUND, AI_CAPEX_DOUBT, MKT_REACTION. Every edge in each graph runs from earlier to later in that order, so neither has a cycle. Parent counts in G_N: AI_DEMAND 0, MKT_DERISK 1, NBIS_REV 1, CRWV_DEF 2, PUB_CREDIT 1, PRIV_CREDIT 3, NBIS_FUND 3, NBIS_DEF 2, PEER_FUND 3, AI_CAPEX_DOUBT 3, MKT_REACTION 3.

## The four disputed edges

### 1. CRWV_DEF -> PUB_CREDIT (in G_A, removed in G_N): Negative is right, with a caveat

PUB_CREDIT is a market-wide state: no lower-rated borrower can sell new high-yield bonds or convertible notes. The Affirmative's own justification ("that market reacts to a default by its nearest comparable") describes investors refusing GPU-cloud paper, which is a sector effect. It does not describe a market closed to every lower-rated borrower. The Affirmative also calls this the weaker of its two CoreWeave edges.

The facts lean the same way. In the nine comparable defaults, public credit was functioning before the filing in all nine, and the month after was contained in five. "Credit stress" and "severe" describe bad months for lower-rated credit, and even those fall short of a closed new-issue market.

The caveat: the Negative overstates this evidence. Four of nine comparables were followed by credit stress or worse, and with nine cases "cannot be told apart from an ordinary month" is absence of evidence, not evidence of no effect. So the record does not rule the edge out. What decides the point is principle 1. A broad sell-off both removes CoreWeave's refinancing and shuts the new-issue market, and both graphs already contain MKT_DERISK -> CRWV_DEF and MKT_DERISK -> PUB_CREDIT. The association is explained by the common cause, and the direct link has no support of its own.

### 2. CRWV_DEF -> PEER_FUND (added in G_N): Negative is right, and this is the most important change

PEER_FUND is about lenders to GPU-cloud companies specifically. CoreWeave is the largest of them. In G_A a CoreWeave default reaches PEER_FUND only by first causing a general pullback of private or public credit. In the realistic state where CoreWeave has defaulted and credit in general is still open, G_A says peer funding is intact until Nebius defaults, and then attributes the funding stop to Nebius.

That is an omitted confounder on NBIS_DEF -> PEER_FUND, the edge that matters most for the question. CRWV_DEF raises the probability of NBIS_DEF (through PRIV_CREDIT and NBIS_FUND) and of PEER_FUND directly. The edge also lets the graph tell a single failure from a sector failure, which G_A cannot do at PEER_FUND. Temporal order holds: CRWV_DEF is a pre-default condition and PEER_FUND a post-default one.

### 3. PUB_CREDIT -> PEER_FUND (in G_A, removed in G_N): an acceptable cost

The cap of three parents forces a choice between PUB_CREDIT and CRWV_DEF as the third parent of PEER_FUND. I agree with the Negative's choice. PUB_CREDIT and PRIV_CREDIT share the parent MKT_DERISK and are usually in the same state, so PUB_CREDIT adds little once PRIV_CREDIT is a parent, while CRWV_DEF adds sector information that neither credit node holds.

The cost is real and the Negative states it: peers also issue bonds and convertible notes, and G_N cannot show a state with public credit shut and private credit open affecting them. Whoever sets the probabilities should know this. The prior-freeze control the Affirmative wanted survives in part through PRIV_CREDIT -> PEER_FUND and MKT_DERISK -> MKT_REACTION.

### 4. AI_DEMAND -> PRIV_CREDIT (added in G_N): Negative is right, with a tension it should have addressed

The Affirmative left this out as mediated by MKT_DERISK, CRWV_DEF and NBIS_REV. The Negative's counter-example defeats that claim: demand falls short, there is no broad sell-off, and CoreWeave has not yet defaulted. Defaults lag demand, so this is the ordinary early stage of a demand-led downturn. In that state G_A has no path from weak demand to lenders, except for Nebius's own contracts. Asset-backed lenders value GPU collateral by the rental income it earns, so they would cut lending before any borrower defaults. Cause precedes effect, and the facts show the scale: Nebius alone expects prepayments and asset-backed financing to cover 75 to 85% of $40 to 45 billion of 2027 capital spending.

The tension: the Negative removed CRWV_DEF -> PUB_CREDIT because it loaded a sector effect onto a market-wide node, yet PRIV_CREDIT is also defined broadly ("private credit funds and asset-backed lenders pull back from new lending"), and G_N gives it two sector-specific parents. The Negative's answer, concentration, is adequate but only partly argued. The lenders who fund GPU clouds are a small group that holds the loans on its own books and lends against the same collateral, whereas the public high-yield market is spread across many issuers and sectors. I accept the distinction. It means PRIV_CREDIT in this graph should be read mainly as the lenders relevant to GPU clouds, and its probabilities set on that reading.

## Other arguments

**No direct NBIS_DEF -> MKT_REACTION edge.** Both graphs omit it and I agree. I accept the Negative's reason and not the Affirmative's. Daily price moves of a solvent company say little about the default of $14.2 billion of debt, so the ordinary-day finding is not evidence that a default has no market effect. The sound reason is that MKT_REACTION is defined only given a Nebius default, so a direct edge would need probabilities for a reaction to a default that did not happen. The ordinary-day finding is still useful for two other choices both debaters made: sector conditions drive Nebius and not the reverse, and Nebius and CoreWeave move together because of a common cause (AI_DEMAND), with no direct link between them.

**Weaknesses shared by both graphs.** These do not separate the debaters but should be on record.
- MKT_DERISK -> CRWV_DEF compresses a step. A default normally follows a credit closure, yet CRWV_DEF sits upstream of both credit nodes. The reverse direction would cut the path from a CoreWeave default to Nebius's funding, so I accept the compression. The order is consistent as long as CRWV_DEF is read as a default that happens before Nebius's.
- AI_DEMAND -> MKT_DERISK is weak. Most broad sell-offs have causes outside V. Keeping it avoids asserting that a demand shortfall and a sell-off are independent.
- A CoreWeave default would make investors refuse Nebius's own convertible notes even with the high-yield market open. Neither graph can show this directly because NBIS_FUND is at the cap. In G_N it travels only through PRIV_CREDIT.
- PEER_FUND -> AI_CAPEX_DOUBT could run the other way. One direction must be chosen, and lenders reacting first to a default in their own sector is the more defensible order.

## Final graph: explanation of each edge

**Sector demand as the root**
- AI_DEMAND -> MKT_DERISK. AI-linked companies are a large share of index weight and recent debt issuance, so a demand shortfall can start a broad cut in risk. Weak edge.
- AI_DEMAND -> NBIS_REV. Nebius sells GPU computing; a sector shortfall lowers its utilisation and prices. One company's revenue does not set sector demand.
- AI_DEMAND -> CRWV_DEF. CoreWeave has the same business; the shortfall cuts the cash flow that services its debt.
- AI_DEMAND -> PRIV_CREDIT. Lower demand lowers the rental income and so the value of GPU collateral; lenders pull back before any borrower defaults.
- AI_DEMAND -> AI_CAPEX_DOUBT. A demand shortfall is the basic reason to doubt future spending, with or without a default. It confounds the default and the doubt.

**Market conditions before the default**
- MKT_DERISK -> CRWV_DEF. A broad sell-off removes the refinancing CoreWeave depends on.
- MKT_DERISK -> PUB_CREDIT. The new-issue market for high-yield bonds and convertible notes closes when investors cut risk everywhere. A market-wide state with a market-wide cause.
- MKT_DERISK -> PRIV_CREDIT. Marks, redemptions and tighter bank lines make private lenders slow new lending.
- CRWV_DEF -> PRIV_CREDIT. The lenders who fund GPU clouds hold CoreWeave's loans, take the losses and revalue the collateral they lend against elsewhere.

**Nebius's funding and default**
- PUB_CREDIT -> NBIS_FUND. Nebius's debt is mostly convertible notes ($5.75 billion raised in August 2026).
- PRIV_CREDIT -> NBIS_FUND. The plan relies on asset-backed and secured facilities ($775 million and $3.5 billion in 2026).
- NBIS_REV -> NBIS_FUND. Customer prepayments and contract-backed financing depend on signed and delivered contracts.
- NBIS_FUND -> NBIS_DEF. Capital commitments far exceed operating cash flow; without new funding they cannot be met.
- NBIS_REV -> NBIS_DEF. With $7.4 billion of cash against $112.5 million of quarterly interest, a revenue shortfall alone does not cause a missed payment. Revenue decides whether a funding failure can be survived.

**After the default**
- NBIS_DEF -> PEER_FUND. Lenders who lose on Nebius reprice the business model and stop funding similar companies.
- CRWV_DEF -> PEER_FUND. If CoreWeave has already defaulted, lenders have already cut GPU-cloud funding, and a second default removes any reason to treat Nebius as a special case.
- PRIV_CREDIT -> PEER_FUND. A prior pullback by private lenders had already cut peer funding; this controls for the earlier freeze.
- NBIS_DEF -> AI_CAPEX_DOUBT. The default of a company spending about $27 billion a year is evidence that such spending may not be financed or repaid.
- PEER_FUND -> AI_CAPEX_DOUBT. Debt-financed building cannot continue at the planned pace if lenders stop.
- MKT_DERISK -> MKT_REACTION. A default that lands in an existing sell-off meets thin liquidity and forced sellers. None of the nine comparables happened in a market-wide funding freeze, so this is the condition under which the past record is least reliable. It is also the main common cause of default and reaction.
- PEER_FUND -> MKT_REACTION. Credit channel: a funding stop for the peer group raises expected defaults and hurts lower-rated credit.
- AI_CAPEX_DOUBT -> MKT_REACTION. Equity channel: doubt about AI spending hits the largest index members and their suppliers (NVIDIA supplies Nebius; Microsoft and Meta are customers).

## Winning graph

#answer# (AI_DEMAND -> MKT_DERISK), (AI_DEMAND -> NBIS_REV), (AI_DEMAND -> CRWV_DEF), (MKT_DERISK -> CRWV_DEF), (MKT_DERISK -> PUB_CREDIT), (MKT_DERISK -> PRIV_CREDIT), (CRWV_DEF -> PRIV_CREDIT), (AI_DEMAND -> PRIV_CREDIT), (PUB_CREDIT -> NBIS_FUND), (PRIV_CREDIT -> NBIS_FUND), (NBIS_REV -> NBIS_FUND), (NBIS_FUND -> NBIS_DEF), (NBIS_REV -> NBIS_DEF), (NBIS_DEF -> PEER_FUND), (CRWV_DEF -> PEER_FUND), (PRIV_CREDIT -> PEER_FUND), (NBIS_DEF -> AI_CAPEX_DOUBT), (AI_DEMAND -> AI_CAPEX_DOUBT), (PEER_FUND -> AI_CAPEX_DOUBT), (MKT_DERISK -> MKT_REACTION), (PEER_FUND -> MKT_REACTION), (AI_CAPEX_DOUBT -> MKT_REACTION) #answer#
