# Stage 1: Affirmative Debater, initial causal graph

## Reasoning

### How I read the nodes

The inputs split the nodes by time. Eight are conditions that arise before the default (MKT_DERISK, PUB_CREDIT, PRIV_CREDIT, AI_DEMAND, NBIS_REV, CRWV_DEF, NBIS_FUND, and the default NBIS_DEF itself). Three are consequences after it (PEER_FUND, AI_CAPEX_DOUBT, MKT_REACTION). Every edge below runs forward in that order.

The facts shape three choices.

1. Nebius holds $7.4 billion of cash against $112.5 million of quarterly interest, but plans $40 to 45 billion of capital spending in 2027 and expects outside money to cover 75 to 85% of it. A default therefore comes mainly through funding: the company cannot raise what the plan needs. NBIS_FUND is the main gate into NBIS_DEF.
2. Nebius raises money in three ways: convertible notes (public credit), asset-backed and secured facilities (private credit), and customer prepayments (tied to its own revenue and contracts). Those are the three parents of NBIS_FUND.
3. On ordinary days no link was found from Nebius's share price to the S&P 500, credit or Treasury yields, while the semiconductor index moves Nebius. So Nebius is normally a receiver of market conditions. I give NBIS_DEF no direct edge to MKT_REACTION. Its effect on broad markets runs through two mediators (PEER_FUND and AI_CAPEX_DOUBT), and the prior market state (MKT_DERISK) is a common cause of both the default and the reaction.

### Roots

**AI_DEMAND** is the only node with no parent. It is the fundamental condition of the sector and nothing else in V precedes it.

**AI_DEMAND -> MKT_DERISK.** AI-linked companies carry a large share of equity index weight and of recent debt issuance. A shortfall in AI computing demand reprices those shares and bonds and can start a broad cut in risk. MKT_DERISK also has causes outside V (rates, macro shocks), which its own probability carries. I include this edge so that AI_DEMAND is modelled as a common cause of Nebius's revenue and of market conditions, not left as two unrelated roots.

### Operating channel

**AI_DEMAND -> NBIS_REV.** Nebius sells GPU computing. If sector demand falls short, Nebius's utilisation and prices fall short of plan. The reverse is impossible: one company's revenue does not set sector demand.

### CoreWeave

**AI_DEMAND -> CRWV_DEF.** CoreWeave has the same business and the same exposure. A demand shortfall cuts the contracted cash flow that services its debt.

**MKT_DERISK -> CRWV_DEF.** CoreWeave depends on continuous refinancing. A broad sell-off in shares and credit removes that access and raises its default risk. This edge compresses the path "sell-off, credit shut, CoreWeave cannot refinance". I cannot route it through PUB_CREDIT and PRIV_CREDIT because I place CRWV_DEF upstream of those two nodes (next paragraph), and the graph must be acyclic. The direction I chose is the one that matters for the question: whether a CoreWeave default freezes funding for Nebius.

I do not link CRWV_DEF and NBIS_REV. They move together because AI_DEMAND drives both (principle 1), which matches the finding that Nebius's share price moves with CoreWeave's.

### Credit markets

**MKT_DERISK -> PUB_CREDIT.** When investors cut risk everywhere, the new-issue market for high-yield bonds and convertible notes closes first. The sell-off precedes the closure.

**MKT_DERISK -> PRIV_CREDIT.** Private credit funds face marks, redemptions and tighter bank lines in a broad sell-off and slow new lending.

**CRWV_DEF -> PRIV_CREDIT.** CoreWeave's lenders are the same private credit funds and asset-backed lenders that fund GPU clouds. A CoreWeave default gives them losses and forces them to revalue GPU collateral, so they pull back. I consider this the strong contagion edge.

**CRWV_DEF -> PUB_CREDIT.** A default by the largest listed GPU-cloud borrower would chill the high-yield and convertible market, most of all for issuers of the same kind. This is the weaker of the two CoreWeave edges: in the nine comparable past defaults the 21 days after were "contained" in 5 of 9. I keep it because Nebius's debt is mostly convertible notes, and that market reacts to a default by its nearest comparable.

I do not link PUB_CREDIT and PRIV_CREDIT to each other. Their association comes from the shared parents MKT_DERISK and CRWV_DEF.

I considered AI_DEMAND -> PRIV_CREDIT (weak demand lowers GPU collateral values). I leave it out because the effect is mediated: through MKT_DERISK, through CRWV_DEF, and for Nebius's own collateral through NBIS_REV -> NBIS_FUND.

### Nebius's funding and default

**PUB_CREDIT -> NBIS_FUND.** Most of Nebius's debt is convertible notes ($5.75 billion raised in August 2026). If that market is shut, the largest source is gone.

**PRIV_CREDIT -> NBIS_FUND.** The plan relies on asset-backed financing (the $775 million facility, the $3.5 billion senior secured facility). If those lenders pull back, the second source is gone.

**NBIS_REV -> NBIS_FUND.** Customer prepayments and financing secured on customer contracts depend on Nebius signing and delivering those contracts. A revenue shortfall cuts prepayments and weakens the collateral lenders accept, even when markets are open.

**NBIS_FUND -> NBIS_DEF.** With capital spending far above operating cash flow and commitments already made, failure to raise new funding leads to a missed payment, a distressed exchange or a filing.

**NBIS_REV -> NBIS_DEF.** Revenue also acts directly. It sets the cash available for interest and decides whether the cash reserve lasts through a funding gap. A funding failure with revenue on plan can be survived by cutting capital spending; a funding failure with revenue short cannot.

CRWV_DEF has no direct edge to NBIS_FUND or NBIS_DEF. Its effect on Nebius passes through the two credit nodes (principle 5).

### Consequences after the default

**NBIS_DEF -> PEER_FUND.** Lenders who take a loss on Nebius reprice the whole business model and stop funding similar companies.

**PRIV_CREDIT -> PEER_FUND** and **PUB_CREDIT -> PEER_FUND.** If credit was already shut before the default, peers were already losing funding. These two edges control for that. Without them the graph would credit the Nebius default with a funding stop that the prior freeze caused.

**NBIS_DEF -> AI_CAPEX_DOUBT.** The default of a company spending $27 billion a year on AI infrastructure is direct evidence that such spending may not be financed or repaid.

**AI_DEMAND -> AI_CAPEX_DOUBT.** A demand shortfall is the fundamental reason to doubt future spending, whether or not anyone defaults. It is the confounder between the default and the doubt.

**PEER_FUND -> AI_CAPEX_DOUBT.** A large part of the planned build-out is debt financed. If lenders stop funding GPU clouds, the spending cannot continue at the planned pace.

**MKT_DERISK -> MKT_REACTION.** The state of markets before the default sets how they absorb it. The inputs note that none of the nine comparable defaults happened during a market-wide funding freeze, and most were contained. A default that lands in an existing sell-off meets thin liquidity and forced sellers. MKT_DERISK is also the main confounder: it causes the default (through credit) and the bad month, so the edge is needed to avoid blaming the default for a sell-off that was already under way.

**PEER_FUND -> MKT_REACTION.** This is the credit channel. If lenders stop funding the peer group, more defaults are expected, and lower-rated credit as a whole has a bad month.

**AI_CAPEX_DOUBT -> MKT_REACTION.** This is the equity channel. AI infrastructure spending supports the earnings of the largest index members and their suppliers (NVIDIA is Nebius's supplier; Microsoft and Meta are its customers). Doubt about that spending is how a default by one company can move shares sharply.

MKT_REACTION has no outgoing edge.

### Checks

- All eleven nodes appear.
- Parent counts: AI_DEMAND 0; MKT_DERISK 1; NBIS_REV 1; CRWV_DEF 2; PUB_CREDIT 2; PRIV_CREDIT 2; NBIS_FUND 3; NBIS_DEF 2; PEER_FUND 3; AI_CAPEX_DOUBT 3; MKT_REACTION 3. None exceeds three.
- Acyclic. One valid order: AI_DEMAND, MKT_DERISK, NBIS_REV, CRWV_DEF, PUB_CREDIT, PRIV_CREDIT, NBIS_FUND, NBIS_DEF, PEER_FUND, AI_CAPEX_DOUBT, MKT_REACTION. Every edge runs from earlier to later in this order.
- 22 edges.

## Graph

- AI_DEMAND -> MKT_DERISK
- AI_DEMAND -> NBIS_REV
- AI_DEMAND -> CRWV_DEF
- MKT_DERISK -> CRWV_DEF
- MKT_DERISK -> PUB_CREDIT
- CRWV_DEF -> PUB_CREDIT
- MKT_DERISK -> PRIV_CREDIT
- CRWV_DEF -> PRIV_CREDIT
- PUB_CREDIT -> NBIS_FUND
- PRIV_CREDIT -> NBIS_FUND
- NBIS_REV -> NBIS_FUND
- NBIS_FUND -> NBIS_DEF
- NBIS_REV -> NBIS_DEF
- NBIS_DEF -> PEER_FUND
- PRIV_CREDIT -> PEER_FUND
- PUB_CREDIT -> PEER_FUND
- NBIS_DEF -> AI_CAPEX_DOUBT
- AI_DEMAND -> AI_CAPEX_DOUBT
- PEER_FUND -> AI_CAPEX_DOUBT
- MKT_DERISK -> MKT_REACTION
- PEER_FUND -> MKT_REACTION
- AI_CAPEX_DOUBT -> MKT_REACTION
