# Causal graph around a Nebius default

## 1. Temporal order

The node definitions fix most of the ordering: causes arise before the default, consequences after it.

| Tier | Nodes | Why here |
|---|---|---|
| 0. Sector fundamentals | AI_DEMAND | Real demand for computing is slow-moving and comes first; nothing else in V can cause it within the horizon |
| 1. Market-wide conditions | MKT_DERISK, then PUB_CREDIT and PRIV_CREDIT | The state of markets before the default |
| 2. Company fundamentals | NBIS_REV, then NBIS_FUND | Nebius's own shortfall and its funding failure |
| 3. The event | NBIS_DEF | |
| 4. Consequences | PEER_FUND, then CRWV_DEF, then AI_CAPEX_DOUBT | PEER_FUND speaks of "other" GPU-cloud companies, so it is defined relative to Nebius's default |
| 5. Outcome | MKT_REACTION | Measured over the 21 trading days after the default; no outgoing link |

Two placements needed a choice.

- **CRWV_DEF** could sit before or after the Nebius default. I place it after, as the end of the contagion chain NBIS_DEF -> PEER_FUND -> CRWV_DEF. The metadata says Nebius's share price "moves with" CoreWeave's, which is co-movement without direction. I read that as common causes (AI demand, credit conditions), not as one company driving the other. The cost of this choice: a CoreWeave default that comes first and shuts Nebius out of funding is not represented as a direct path. It is carried only by the shared parents.
- **AI_CAPEX_DOUBT** could sit before the default (as a cause of funding withdrawal) or after it (as the channel to broad markets). I place it after. It is the investors' belief that a default updates, and it is the only node that links a GPU-cloud failure to the large listed companies that dominate share indices. Placing it both before and after would create a cycle.

## 2. Links and rationale

### Before the default

1. **AI_DEMAND -> NBIS_REV.** Nebius sells AI computing. A sector-wide shortfall in demand lowers its utilisation, prices and customer prepayments, so its revenue misses plan. Revenue can also miss for company reasons (delayed build-outs); that is the node's own variation.
2. **AI_DEMAND -> MKT_DERISK.** AI-linked companies are a large share of share-index value in 2026. A sector-wide demand shortfall hits those shares and can spread into a broad sell-off. The metadata supports the direction: the semiconductor index moves Nebius, and Nebius does not move broad markets. MKT_DERISK can also arise for unrelated macro reasons.
3. **MKT_DERISK -> PUB_CREDIT.** A broad sell-off in shares and credit widens spreads and stops new high-yield and convertible issuance. Convertibles need both a credit bid and a share price, so they close fast.
4. **MKT_DERISK -> PRIV_CREDIT.** Private credit funds face redemptions, mark-downs and tighter bank financing lines in a sell-off, and they pull back from new lending.
5. **AI_DEMAND -> PRIV_CREDIT.** Asset-backed lending to data centres rests on GPU collateral values and contracted cash flows. Weak demand lowers both, so these lenders cut new lending even if broad markets are calm. This is a separate mechanism from link 4.
6. **PUB_CREDIT -> NBIS_FUND.** Nebius's debt is mostly convertible notes ($5.75 billion raised in August 2026) and it has no credit rating found. If the public market is shut to lower-rated borrowers, that source is gone.
7. **PRIV_CREDIT -> NBIS_FUND.** The company expects asset-backed financing and prepayments to cover 75 to 85% of 2027 capital spending of $40 to 45 billion. A pull-back by private and asset-backed lenders removes most of the plan's funding.
8. **NBIS_REV -> NBIS_FUND.** Lenders lend against contracted revenue, and prepayments are themselves a funding source. A revenue miss lowers both, whatever the state of markets.
9. **NBIS_FUND -> NBIS_DEF.** Capital spending of about $27 billion a year against $7.4 billion of cash means the company depends on continuous new funding. Without it, the cash runs out and commitments and debt cannot both be met.
10. **NBIS_REV -> NBIS_DEF.** Interest expense ($112.5 million a quarter) already exceeds income from operations ($50.4 million). A revenue shortfall cuts the cash available for debt service directly, apart from its effect on funding.

I did not link MKT_DERISK, PUB_CREDIT, PRIV_CREDIT or AI_DEMAND directly to NBIS_DEF. A market condition cannot make a company miss a payment except through its funding or its revenue, so NBIS_FUND and NBIS_REV mediate fully.

### After the default

11. **NBIS_DEF -> PEER_FUND.** A default shows lenders what GPU collateral and customer contracts recover in practice. Lenders reprice or stop lending to companies with the same business model.
12. **PUB_CREDIT -> PEER_FUND.** If the public market is shut to lower-rated borrowers, peers cannot issue either. This is close to definitional.
13. **PRIV_CREDIT -> PEER_FUND.** The same for asset-backed and private lenders, who fund most of the peers' capital spending.
14. **PEER_FUND -> CRWV_DEF.** CoreWeave follows the same model of continuous debt-funded building. Cut off from funding, it faces the same mechanism as link 9.
15. **AI_DEMAND -> CRWV_DEF.** Weak sector demand cuts CoreWeave's revenue directly. V has no CoreWeave revenue node, so this link is direct.
16. **NBIS_DEF -> AI_CAPEX_DOUBT.** The failure of a large builder tells investors that the financing behind the build-out is fragile.
17. **CRWV_DEF -> AI_CAPEX_DOUBT.** A second failure turns a company story into a sector story.
18. **AI_DEMAND -> AI_CAPEX_DOUBT.** A demand shortfall undermines the reason for the spending, with or without any default.
19. **AI_CAPEX_DOUBT -> MKT_REACTION.** Doubt about AI spending reprices the suppliers and large customers (NVIDIA, Microsoft, Meta are named in the metadata), which carry heavy index weight. This is the main route from a GPU-cloud default to broad share and credit markets.
20. **CRWV_DEF -> MKT_REACTION.** Two defaults bring larger direct losses to holders of convertible notes, high-yield bonds and private loans, and forced selling. This acts on credit apart from the change in belief.
21. **MKT_DERISK -> MKT_REACTION.** Markets already selling off are fragile, and a sell-off under way tends to continue into the measured window.

## 3. Confounders accounted for

- **NBIS_DEF and MKT_REACTION.** MKT_DERISK and AI_DEMAND cause both the default (through funding and revenue) and the later market move (link 21; links 18 and 19). Without these links, the graph would credit the default with a market move that the pre-existing conditions produced. The metadata makes this point: all nine comparable defaults happened with credit markets functioning, so the record says little about a default inside a funding freeze.
- **NBIS_DEF and CRWV_DEF.** AI_DEMAND, PUB_CREDIT and PRIV_CREDIT reach both companies. Only the remainder goes through the contagion chain (links 11 and 14).
- **NBIS_DEF and PEER_FUND.** Credit conditions cause both (links 6, 7, 12, 13), so not all of a peer funding stop after a default is contagion.
- **NBIS_DEF and AI_CAPEX_DOUBT.** AI_DEMAND causes both (links 1, 18).
- **PUB_CREDIT and PRIV_CREDIT.** They move together because of MKT_DERISK, not because one causes the other.

## 4. Links considered and left out

- **NBIS_DEF -> MKT_REACTION (direct).** Left out. On ordinary days no link runs from Nebius's share price to the S&P 500, the Nasdaq, credit or Treasury yields. In the nine comparable defaults, the average market move cannot be told apart from an ordinary month, and five of nine were contained. So the default alone does not move broad markets. It does so through doubt about AI spending and through a second default, which links 16, 11, 14, 19 and 20 carry. The three-parent limit also forced a choice, and the three kept explain more.
- **PEER_FUND -> MKT_REACTION.** Left out. GPU-cloud borrowers are a small part of lower-rated credit. The effect passes through CRWV_DEF.
- **AI_CAPEX_DOUBT -> PEER_FUND.** Plausible, but together with links 14 and 17 it would close a cycle. Lenders respond to the default itself (link 11).
- **MKT_DERISK -> NBIS_FUND.** Mediated by the two credit nodes.
- **AI_DEMAND -> NBIS_FUND.** Mediated by NBIS_REV and PRIV_CREDIT.

## 5. Checks

- All eleven nodes appear.
- Parents per node: AI_DEMAND 0, MKT_DERISK 1, PUB_CREDIT 1, NBIS_REV 1, PRIV_CREDIT 2, NBIS_DEF 2, CRWV_DEF 2, NBIS_FUND 3, PEER_FUND 3, AI_CAPEX_DOUBT 3, MKT_REACTION 3. None exceeds three.
- MKT_REACTION has no outgoing link.
- Acyclic: every link runs forward in this order: AI_DEMAND, MKT_DERISK, PUB_CREDIT, PRIV_CREDIT, NBIS_REV, NBIS_FUND, NBIS_DEF, PEER_FUND, CRWV_DEF, AI_CAPEX_DOUBT, MKT_REACTION.
- 21 links.

#answer# (AI_DEMAND -> NBIS_REV), (AI_DEMAND -> MKT_DERISK), (MKT_DERISK -> PUB_CREDIT), (MKT_DERISK -> PRIV_CREDIT), (AI_DEMAND -> PRIV_CREDIT), (PUB_CREDIT -> NBIS_FUND), (PRIV_CREDIT -> NBIS_FUND), (NBIS_REV -> NBIS_FUND), (NBIS_FUND -> NBIS_DEF), (NBIS_REV -> NBIS_DEF), (NBIS_DEF -> PEER_FUND), (PUB_CREDIT -> PEER_FUND), (PRIV_CREDIT -> PEER_FUND), (PEER_FUND -> CRWV_DEF), (AI_DEMAND -> CRWV_DEF), (NBIS_DEF -> AI_CAPEX_DOUBT), (CRWV_DEF -> AI_CAPEX_DOUBT), (AI_DEMAND -> AI_CAPEX_DOUBT), (AI_CAPEX_DOUBT -> MKT_REACTION), (CRWV_DEF -> MKT_REACTION), (MKT_DERISK -> MKT_REACTION) #answer#
