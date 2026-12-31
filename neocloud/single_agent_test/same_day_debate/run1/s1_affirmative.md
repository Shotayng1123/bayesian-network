# Affirmative: initial causal graph

## 1. How I ordered the nodes in time

The inputs say causes arise before the default and consequences after it. I place the eleven nodes in three layers.

**Before the default (background conditions and Nebius's own path)**
AI_DEMAND, MKT_DERISK, PUB_CREDIT, PRIV_CREDIT, NBIS_REV, NBIS_FUND

**The event**
NBIS_DEF

**After the default (consequences)**
PEER_FUND, AI_CAPEX_DOUBT, CRWV_DEF, MKT_REACTION

Three placements need a word, because each node could arguably sit on either side of the default.

- **PEER_FUND** is defined as lenders stopping funding to *other* GPU-cloud companies. "Other" only has meaning relative to Nebius, so I read it as the contagion step that follows the default. The general credit conditions that would also push lenders that way (PUB_CREDIT, PRIV_CREDIT) are kept as its parents, so the pre-default part of the story is not lost.
- **AI_CAPEX_DOUBT** is a belief held by investors. A default of a company whose named customers are Microsoft and Meta is exactly the kind of news that changes that belief, so I place it after the default, with AI_DEMAND kept as a pre-default parent.
- **CRWV_DEF** is placed after the default. The question is what a Nebius default sets off, and a second default is the main contagion outcome. The common cause of both defaults (AI_DEMAND) is a parent of CRWV_DEF, so the graph does not claim that all co-movement of the two defaults is contagion.

Topological order (proves the graph is acyclic):
AI_DEMAND, MKT_DERISK, PUB_CREDIT, PRIV_CREDIT, NBIS_REV, NBIS_FUND, NBIS_DEF, PEER_FUND, CRWV_DEF, AI_CAPEX_DOUBT, MKT_REACTION.
Every edge below runs from an earlier node in this list to a later one.

## 2. The edges and why each one is there

### Background conditions

**AI_DEMAND -> MKT_DERISK.** AI-related companies are a large share of share-index value and of recent debt issuance. A sector-wide shortfall in AI computing demand hits the earnings outlook of the largest index members and their suppliers, which is enough to start a broad cut in risk. This is the weakest edge in the graph: broad de-risking has many other causes (rates, growth, policy) that are outside V, and they live in the unexplained part of MKT_DERISK. I keep the edge because leaving it out would assert that a sector-wide AI demand shortfall and a broad sell-off are independent, which is not plausible in 2026.

**MKT_DERISK -> PUB_CREDIT.** New high-yield bonds and convertible notes are sold only when investors are willing to add risk. In a broad sell-off of shares and credit, issuance windows for lower-rated borrowers close. Convertibles depend on both legs (share price and credit spread), so they are hit twice.

**MKT_DERISK -> PRIV_CREDIT.** Private credit funds and asset-backed lenders finance themselves with bank lines, investor commitments and securitisation. In a broad sell-off those sources tighten, marks fall and redemption requests rise, so new lending is cut.

I do **not** add PUB_CREDIT -> PRIV_CREDIT. The two move together because MKT_DERISK drives both (principle 1). The direct effect is ambiguous in sign: when public markets shut, private lenders have at times stepped in and lent more.

### Nebius's own path to default

**AI_DEMAND -> NBIS_REV.** Nebius sells GPU capacity. If demand across the sector is short of expectations, utilisation, pricing and new contract signings at Nebius fall short of its plan. The ordinary-day evidence fits: Nebius's share price is moved by the semiconductor index, a sector factor, and not the other way round.

**NBIS_REV -> NBIS_FUND.** The company expects customer prepayments and asset-backed financing to cover 75 to 85% of 2027 capital spending of $40 to 45 billion. Both sources are functions of contracted revenue: prepayments come from customers, and asset-backed loans are sized on contracted cash flows from the assets. A revenue shortfall removes the collateral that the funding plan rests on, whatever the state of the wider market.

**PUB_CREDIT -> NBIS_FUND.** Debt is about $14.2 billion, mostly convertible notes, including $5.75 billion sold in August 2026. No credit rating was found, so Nebius borrows as a lower-rated issuer. If the convertible and high-yield markets are shut, that channel is closed to it.

**PRIV_CREDIT -> NBIS_FUND.** The other channels used in 2026 were a $775 million asset-backed facility and a $3.5 billion senior secured facility. If private and asset-backed lenders pull back, those close too. NBIS_FUND therefore has three parents, one per funding source (customers and contract-backed loans, public markets, private lenders).

**NBIS_FUND -> NBIS_DEF.** Capital spending was about $7.3 billion in one quarter against cash of $7.4 billion, with $27 billion guided for 2026 and $40 to 45 billion for 2027. Without new funding the company cannot meet its purchase commitments and its debt service at the same time for long. A distressed exchange, which the node counts as a default, is the usual outcome when a convertible-heavy issuer loses market access.

**NBIS_REV -> NBIS_DEF.** A direct edge beside the path through NBIS_FUND. Interest expense was $112.5 million in the quarter against income from operations of $50.4 million, so coverage from operations is already below one. A revenue shortfall reduces the cash available for interest and may breach terms of the secured facilities even if no new funding were needed.

I do **not** add PUB_CREDIT, PRIV_CREDIT or MKT_DERISK -> NBIS_DEF. Credit conditions do not make a company miss a payment by themselves; they act by denying it funding, so NBIS_FUND is the mediator (principle 5). I also do not add AI_DEMAND -> NBIS_DEF: its effect runs through NBIS_REV.

### Consequences of the default

**NBIS_DEF -> PEER_FUND.** A default gives lenders a realised loss and a first recovery value on GPU collateral and on convertibles of this business model. Lenders to similar companies reprice or stop, because the same collateral and the same customers back their loans. The ordinary-day evidence that Nebius's shares move with CoreWeave's shows that investors already treat the two as one exposure.

**PUB_CREDIT -> PEER_FUND** and **PRIV_CREDIT -> PEER_FUND.** If the public and private credit markets are shut to lower-rated borrowers in general, they are shut to GPU-cloud companies too, default or no default. These two edges are the confounding control for the contagion claim: without them the graph would credit NBIS_DEF with a funding stop that the general credit state had already caused.

**PEER_FUND -> CRWV_DEF.** CoreWeave's model is the same one at larger scale: heavy capital spending financed by continuous new borrowing. If lenders stop funding GPU-cloud companies, it faces the funding gap described for Nebius. I route the contagion from NBIS_DEF to CRWV_DEF through PEER_FUND and add no direct NBIS_DEF -> CRWV_DEF edge: one company's default does not cause another's except through lenders, customers or suppliers, and lenders are the channel present in V.

**AI_DEMAND -> CRWV_DEF.** The common cause. A sector-wide demand shortfall cuts CoreWeave's revenue as it cuts Nebius's. V has no node for CoreWeave's revenue, so the edge is direct. With it, the graph separates "both default because demand fell" from "CoreWeave defaults because Nebius did".

**NBIS_DEF -> AI_CAPEX_DOUBT.** The default is public evidence that a planned build-out of this kind could not be financed. Investors revise how much of the announced spending will happen.

**AI_DEMAND -> AI_CAPEX_DOUBT.** If demand is short of expectations, investors doubt the spending plans built on those expectations, with or without a default. This is the confounder between NBIS_DEF and AI_CAPEX_DOUBT (AI_DEMAND -> NBIS_REV -> NBIS_DEF on one side, AI_DEMAND -> AI_CAPEX_DOUBT on the other).

**PEER_FUND -> AI_CAPEX_DOUBT.** A large part of planned AI infrastructure spending is debt-financed by companies of this type. If their lenders stop, the spending cannot take place at the planned pace, which is a mechanical reason for doubt and separate from the signal carried by the default.

**MKT_DERISK -> MKT_REACTION.** The state of markets going into the default sets how the 21 days after it go. A sell-off already under way tends to continue, and a fragile market amplifies a shock that a calm one absorbs. This is also the main confounder of the question itself: MKT_DERISK raises the chance of the default (through PUB_CREDIT and PRIV_CREDIT to NBIS_FUND) and worsens the month after it. The historical record supports giving this background state its own edge: in all nine comparable bankruptcies public credit was functioning beforehand, and five of nine reactions were contained. The inputs give no case of a default during a funding freeze, so the size of this effect is not measured.

**AI_CAPEX_DOUBT -> MKT_REACTION.** This is the channel by which a default of a company too small to matter by its own debt can move broad markets. If investors doubt AI infrastructure spending, the affected names are the chip makers, the large cloud companies and the lower-rated issuers that financed data centres, which together are large enough to move share indices and lower-rated credit.

**CRWV_DEF -> MKT_REACTION.** A second default in the same month turns a single-name event into a sector event. It adds to realised losses in convertible, high-yield and private credit portfolios and gives the forced selling that separates "credit stress" from "severe".

### Edges I considered and left out

- **NBIS_DEF -> MKT_REACTION (direct).** MKT_REACTION is defined on the 21 days after a Nebius default, so the default is its setting, but I give it no direct edge. The ordinary-day evidence found no link from Nebius's share price to the S&P 500, the Nasdaq, credit or Treasury yields; debt of $14.2 billion is small against the markets concerned; and the nine comparable bankruptcies produced an average move that cannot be told apart from an ordinary month. Whatever effect the default has on broad markets must pass through what it does to the sector: AI_CAPEX_DOUBT, PEER_FUND and CRWV_DEF. Those mediators are in the graph (principle 5). The parent limit of three also forces a choice, and MKT_DERISK, AI_CAPEX_DOUBT and CRWV_DEF each carry information the default alone does not.
- **PEER_FUND -> MKT_REACTION (direct).** Its effect on broad markets runs through CRWV_DEF (realised losses) and AI_CAPEX_DOUBT (the spending outlook).
- **PUB_CREDIT or PRIV_CREDIT -> MKT_REACTION.** Both are consequences of MKT_DERISK, which is already a parent. Adding them would count the same background state twice.
- **CRWV_DEF -> AI_CAPEX_DOUBT.** Plausible, but AI_CAPEX_DOUBT already has three parents, and the doubt forms faster than a second default can occur. CRWV_DEF keeps its own edge to MKT_REACTION.
- **AI_DEMAND -> PRIV_CREDIT.** PRIV_CREDIT describes private lenders pulling back in general. The AI-specific pull-back is PEER_FUND and NBIS_FUND, which already depend on AI_DEMAND through NBIS_REV and NBIS_DEF.
- **CRWV_DEF -> NBIS_DEF.** The opposite direction of contagion is equally possible in the world. A DAG allows one direction, and the question fixes the Nebius default as the starting point. The shared causes of the two defaults (AI_DEMAND, and credit conditions through NBIS_FUND and PEER_FUND) are in the graph, so the correlation between them is not attributed to contagion alone.

## 3. Checks against the constraints

- All eleven nodes appear, by their exact names.
- Parents per node: AI_DEMAND 0; MKT_DERISK 1; PUB_CREDIT 1; PRIV_CREDIT 1; NBIS_REV 1; NBIS_FUND 3; NBIS_DEF 2; PEER_FUND 3; CRWV_DEF 2; AI_CAPEX_DOUBT 3; MKT_REACTION 3. None exceeds three.
- MKT_REACTION has no outgoing edge.
- The graph is acyclic (topological order in section 1).
- 21 edges.

## 4. The graph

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
- AI_DEMAND -> AI_CAPEX_DOUBT
- PEER_FUND -> AI_CAPEX_DOUBT
- MKT_DERISK -> MKT_REACTION
- AI_CAPEX_DOUBT -> MKT_REACTION
- CRWV_DEF -> MKT_REACTION
