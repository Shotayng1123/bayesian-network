# Stage 1: Causal Affirmative Debater: initial causal graph

## Reasoning

### Temporal layers

The inputs fix the horizon: causes arise before the Nebius default, consequences after it. I order the nodes in four layers and allow links only from an earlier layer to a later one, or within a layer where the order is argued below.

1. Background conditions before the default: AI_DEMAND, MKT_DERISK, PUB_CREDIT, PRIV_CREDIT, CRWV_DEF, NBIS_REV.
2. Nebius's own funding position: NBIS_FUND.
3. The event: NBIS_DEF.
4. Consequences after the default: PEER_FUND, AI_CAPEX_DOUBT, and last MKT_REACTION.

A topological order that the graph below respects: AI_DEMAND, MKT_DERISK, PUB_CREDIT, NBIS_REV, CRWV_DEF, PRIV_CREDIT, NBIS_FUND, NBIS_DEF, PEER_FUND, AI_CAPEX_DOUBT, MKT_REACTION.

### Root cause

**AI_DEMAND** is the only root. It is a real-economy condition (customers buy less AI computing than expected) and nothing else in V is a plausible cause of it within the horizon. A shut credit market or a default does not make customers want less computing; it changes who can supply it.

### Edges and their rationale

**AI_DEMAND -> NBIS_REV.** Nebius sells GPU computing. A sector-wide shortfall in demand is the main systematic reason its revenue would miss plan (it is already guiding to the low end of $3.0 to 3.4 billion). Company-specific misses (delays in bringing capacity on line, loss of one contract) sit in the unexplained part of NBIS_REV.

**AI_DEMAND -> CRWV_DEF.** CoreWeave has the same business and the same customers. Weak sector demand hits its contracted and uncontracted revenue and so its ability to service debt. This makes AI_DEMAND a confounder of NBIS_REV and CRWV_DEF: the two companies are distressed together because of a common cause, not because one's revenue causes the other's default. The ordinary-day evidence agrees: Nebius's share price moves with CoreWeave's and both are moved by the semiconductor index, which is the signature of a common driver.

**AI_DEMAND -> MKT_DERISK.** AI-linked companies are a large share of equity indices and of recent bond and loan issuance. A visible shortfall in AI demand is a plausible trigger for a broad cut in risk. MKT_DERISK can also happen for unrelated macro reasons; that part is its own exogenous variation. The reverse direction (a sell-off causing lower AI computing demand) is slower than the horizon and I reject it.

**MKT_DERISK -> PUB_CREDIT.** When investors cut risk across markets, the new-issue window for high-yield bonds and convertible notes is the first thing to close. The shut window is a consequence of the sell-off, not a cause of it.

**MKT_DERISK -> PRIV_CREDIT.** Private credit funds and asset-backed lenders face marks, redemptions and tighter bank financing lines in a broad sell-off and reduce new lending. MKT_DERISK is therefore a confounder of PUB_CREDIT and PRIV_CREDIT: they tend to shut together because of the common cause. I do not add a direct PUB_CREDIT -> PRIV_CREDIT link; the common cause explains the association.

**PUB_CREDIT -> CRWV_DEF.** CoreWeave is a serial issuer of high-yield bonds and convertible notes and must keep refinancing. A shut public market turns a demand problem into a default. Order: the market shuts first, the default follows.

**CRWV_DEF -> PRIV_CREDIT.** CoreWeave's GPU-backed term loans are held by private credit funds and asset-backed lenders. Its default gives those lenders realised losses and, more importantly, the first real test of what GPU collateral recovers. Their reaction is to pull back from new lending. This is the channel by which a CoreWeave default leads to a funding freeze. I direct the link this way (not PRIV_CREDIT -> CRWV_DEF) to keep the graph acyclic; CoreWeave's own funding dependence is carried by PUB_CREDIT -> CRWV_DEF and by MKT_DERISK through it.

**PUB_CREDIT -> NBIS_FUND.** Nebius's debt is mostly convertible notes ($5.75 billion raised in August 2026 alone). If that market is shut, a main source of its funding is gone.

**PRIV_CREDIT -> NBIS_FUND.** The company expects asset-backed financing and customer prepayments to cover 75 to 85% of 2027 capital spending of $40 to 45 billion. If asset-backed lenders pull back, the plan cannot be funded.

**NBIS_REV -> NBIS_FUND.** Lenders advance against contracted revenue, and customer prepayments are themselves a funding source that depends on sales. A revenue miss shrinks both. The reverse effect (no funding, so no new capacity, so less revenue) is real but acts later than the horizon; I keep the direction revenue -> funding to respect acyclicity and temporal order.

Note on a link I considered and routed indirectly: CRWV_DEF -> NBIS_FUND. A CoreWeave default would hurt Nebius's access to funding, but it does so through lenders' behaviour, that is through PRIV_CREDIT (CRWV_DEF -> PRIV_CREDIT -> NBIS_FUND). Principle 5: the mediated path explains it better than a direct link, and NBIS_FUND already has three parents.

**NBIS_FUND -> NBIS_DEF.** With capital spending of about $27 billion in 2026 against $7.4 billion of cash, the company depends on continuous new funding. If it cannot raise it, it must either breach commitments or restructure debt (a distressed exchange counts as default).

**NBIS_REV -> NBIS_DEF.** A direct link besides the one through funding: interest expense is already $112.5 million a quarter against income from operations of $50.4 million. Revenue below plan reduces the cash available for debt service and can breach covenants in secured facilities even when the funding markets are open.

I do not link CRWV_DEF -> NBIS_DEF directly. There is no contractual cross-default between the two companies; the association is explained by the common cause AI_DEMAND and by the path through PRIV_CREDIT and NBIS_FUND.

**NBIS_DEF -> PEER_FUND.** A default by a large listed GPU-cloud company gives lenders a loss and a precedent. They stop funding the remaining companies with the same model.

**PRIV_CREDIT -> PEER_FUND.** The lenders to other GPU-cloud companies are largely the same private credit funds and asset-backed lenders. If they had already pulled back before the default, peer funding is more likely to stop after it.

**CRWV_DEF -> PEER_FUND.** If CoreWeave has also defaulted, the Nebius default is the second of two, and lenders treat it as a problem of the sector, not of one company. This raises the chance that peer funding stops, over and above the general private-credit pullback.

**NBIS_DEF -> AI_CAPEX_DOUBT.** The default shows that a company with named hyperscaler customers could not fund its build-out. Investors revise down how much AI infrastructure spending will happen.

**AI_DEMAND -> AI_CAPEX_DOUBT.** If demand had already fallen short before the default, the default confirms a fundamental problem and doubt is far more likely. If demand was fine and the default was a financing accident, investors can read it as company-specific. AI_DEMAND is thus a confounder between NBIS_DEF and AI_CAPEX_DOUBT and must be a parent of the latter.

**PEER_FUND -> AI_CAPEX_DOUBT.** If lenders stop funding other GPU-cloud companies, part of the planned spending physically cannot happen. That is a mechanical reason for doubt, separate from the signal of the default itself. Order: the funding stop is observed first, the revision of spending expectations follows.

**PEER_FUND -> MKT_REACTION.** This is the credit channel to broad markets. Nebius alone, at $14.2 billion of mostly convertible debt, is small against the lower-rated credit market. A funding stop across the sector puts a much larger stock of debt at risk and is what could give lower-rated credit a bad month.

**AI_CAPEX_DOUBT -> MKT_REACTION.** This is the equity channel. Doubt about AI infrastructure spending hits semiconductor and large technology shares, which weigh heavily in the indices. A "severe" reaction requires shares to fall sharply, and this is the path by which a small company's default could do that.

**MKT_DERISK -> MKT_REACTION.** The state of markets going into the default. The historical record in the inputs says that none of the nine comparable defaults happened during a market-wide funding freeze, and five of nine were contained. A default that lands in markets already cutting risk is a different case from one that lands in calm markets. MKT_DERISK also confounds NBIS_DEF and MKT_REACTION (it helps cause the default through the credit nodes and it shapes the reaction), so it must be a parent of MKT_REACTION or the effect of the default would be overstated.

Why NBIS_DEF is not a direct parent of MKT_REACTION: the node MKT_REACTION is defined as what happens after a Nebius default, and the ordinary-day evidence finds no link from Nebius's share price to the S&P 500, the Nasdaq, credit or Treasury yields. The direct loss is too small to move broad markets. The default acts on broad markets only through contagion to peers (PEER_FUND) and through expectations (AI_CAPEX_DOUBT). Principle 5 again: the mediated paths are the explanation, and the three-parent limit is spent on the three distinct channels.

### Checks

- All eleven nodes appear.
- Parents per node: AI_DEMAND 0; MKT_DERISK 1; PUB_CREDIT 1; NBIS_REV 1; CRWV_DEF 2; PRIV_CREDIT 2; NBIS_FUND 3; NBIS_DEF 2; PEER_FUND 3; AI_CAPEX_DOUBT 3; MKT_REACTION 3. None exceeds three.
- MKT_REACTION has no outgoing link.
- Acyclic: every edge goes forward in the topological order given above.
- 21 edges.

## Graph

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
- PRIV_CREDIT -> PEER_FUND
- CRWV_DEF -> PEER_FUND
- NBIS_DEF -> AI_CAPEX_DOUBT
- AI_DEMAND -> AI_CAPEX_DOUBT
- PEER_FUND -> AI_CAPEX_DOUBT
- MKT_DERISK -> MKT_REACTION
- PEER_FUND -> MKT_REACTION
- AI_CAPEX_DOUBT -> MKT_REACTION
