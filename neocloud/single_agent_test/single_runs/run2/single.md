# Causal graph around a Nebius default (single agent, run 2)

## 1. Time order of the nodes

The inputs say causes arise before the default and consequences after it. I place the nodes in four layers. Every link runs from an earlier layer to a later one, or forward within a layer, so no cycle is possible.

| Layer | Nodes | Why here |
|---|---|---|
| 1. Background conditions (before the default) | AI_DEMAND, MKT_DERISK, PUB_CREDIT, PRIV_CREDIT | Sector demand and the state of markets and credit exist independently of Nebius. The ordinary-day evidence found no link from Nebius's share price to the S&P 500, the Nasdaq, credit or Treasury yields, so Nebius does not drive these. |
| 2. Nebius's own path | NBIS_REV, NBIS_FUND, NBIS_DEF | Revenue shortfall, then a funding failure, then the default. |
| 3. Consequences in the sector | AI_CAPEX_DOUBT, PEER_FUND, CRWV_DEF | Belief changes first, lenders act on it, and a second default follows. |
| 4. Outcome | MKT_REACTION | Defined as the 21 trading days after the default. No outgoing link. |

CRWV_DEF is the one node whose timing is open: CoreWeave could default before or after Nebius. The question is what follows a Nebius default, so I place it after. The ordinary-day finding that Nebius "moves with" CoreWeave while both are moved by the semiconductor index points to shared drivers, not to one company driving the other. I therefore give CRWV_DEF the shared drivers as parents (sector demand, credit conditions) and connect it to Nebius only through the lender channel PEER_FUND, with no direct link between the two defaults.

## 2. Links and their rationale

### Background conditions

1. **AI_DEMAND -> MKT_DERISK.** AI-related companies are a large share of equity indices and of new debt issuance. A sector-wide demand shortfall hits those companies' earnings and valuations, which can set off a broad cut in risk. MKT_DERISK also has causes outside the graph (rates, macro shocks); these sit in its own probability.
2. **MKT_DERISK -> PUB_CREDIT.** When investors sell shares and credit together, new-issue markets for high-yield bonds and convertible notes close first. Convertibles depend on both equity and credit appetite, so a joint sell-off shuts them directly.
3. **MKT_DERISK -> PRIV_CREDIT.** Private credit funds face redemptions, mark-downs and tighter bank financing lines in a broad sell-off, and slow new lending.
4. **AI_DEMAND -> PRIV_CREDIT.** A large part of asset-backed lending in this cycle is secured on GPUs and data-centre contracts. Weak demand lowers GPU rental prices and collateral values, so these lenders pull back even if broad markets are calm. This is a separate channel from link 3.

I do not link PUB_CREDIT and PRIV_CREDIT to each other. They move together because MKT_DERISK drives both (confounder), and the direct effect is ambiguous in sign: private lenders sometimes step in when public markets close.

### Nebius's path to default

5. **AI_DEMAND -> NBIS_REV.** Nebius sells AI computing. A sector shortfall means lower utilisation, lower prices and slower contract ramp-up against a plan that assumes steep growth (revenue of $980.8 million in the quarter, capital spending guidance of $27 billion for 2026 and $40 to 45 billion for 2027).
6. **NBIS_REV -> NBIS_FUND.** The plan relies on customer prepayments and asset-backed financing for 75 to 85% of 2027 capital spending. Both are sized on contracted revenue. A revenue miss cuts prepayments and the borrowing base, and weakens the equity story that convertible buyers need.
7. **PUB_CREDIT -> NBIS_FUND.** Nebius's debt is mostly convertible notes ($5.75 billion raised in August 2026). With no credit rating found, it borrows as a lower-rated issuer. If that market is shut, its main public funding source is gone.
8. **PRIV_CREDIT -> NBIS_FUND.** The asset-backed facility ($775 million) and the senior secured facility ($3.5 billion) come from this lender group, and the plan assumes much more of the same.
9. **NBIS_FUND -> NBIS_DEF.** Capital spending of about $7.3 billion in one quarter against $7.4 billion of cash means the company cannot meet its commitments for long without new money. A funding failure forces a missed payment, a distressed exchange or a filing.
10. **NBIS_REV -> NBIS_DEF.** A direct channel beside funding: income from operations ($50.4 million) already sits below interest expense ($112.5 million). A revenue shortfall erodes debt service capacity and covenant headroom on the secured facilities, which can trigger default even when some funding is still available.

AI_DEMAND, MKT_DERISK and the two credit nodes have no direct link to NBIS_DEF. Their effect is fully carried by NBIS_REV and NBIS_FUND (principle 5: prefer the mediated path).

### Consequences

11. **NBIS_DEF -> AI_CAPEX_DOUBT.** A default of a large GPU cloud whose named customers include Microsoft and Meta is public evidence that the build-out economics can fail. Investors revise their view of planned spending.
12. **AI_DEMAND -> AI_CAPEX_DOUBT.** Weak demand is itself the fundamental reason to doubt continued spending. It is also a confounder: it raises the chance of the default (via NBIS_REV) and of the doubt. Including it prevents the graph from crediting the default with doubt that weak demand would have produced anyway.
13. **NBIS_DEF -> PEER_FUND.** Lenders to a defaulted Nebius take losses and learn the recovery value of GPU collateral. They reprice or stop lending to companies with the same business model. This acts on the lenders' own books and is separate from the general change in belief.
14. **AI_CAPEX_DOUBT -> PEER_FUND.** Lending to GPU clouds is underwritten on continued AI spending by a few large customers. Doubt about that spending removes the case for new loans.
15. **PRIV_CREDIT -> PEER_FUND.** If private and asset-backed lenders were already pulling back before the default, peers lose funding regardless of Nebius. This is a confounder of NBIS_DEF and PEER_FUND (it also feeds NBIS_FUND), so it must be a parent.
16. **PEER_FUND -> CRWV_DEF.** CoreWeave carries heavy debt and needs continuous refinancing and new facilities. If lenders stop, it faces the same path Nebius took. This is the contagion channel from Nebius to CoreWeave.
17. **AI_DEMAND -> CRWV_DEF.** Shared fundamental cause: the same demand shortfall cuts CoreWeave's revenue. The graph has no CoreWeave revenue node, so the link is direct.
18. **PUB_CREDIT -> CRWV_DEF.** CoreWeave is a regular issuer of high-yield bonds and convertibles. A shut public market blocks its refinancing. This is the shared credit cause behind both defaults.

No direct link NBIS_DEF -> CRWV_DEF. One company's default does not mechanically cause the other's. The association between them comes from shared causes (links 17, 18, and PRIV_CREDIT through PEER_FUND) and from lender behaviour (links 13, 16).

### Market outcome

19. **AI_CAPEX_DOUBT -> MKT_REACTION.** The equity channel. AI infrastructure spending supports the earnings of the largest index members (NVIDIA is Nebius's named supplier). Doubt about it moves broad share indices, which the "severe" state requires.
20. **CRWV_DEF -> MKT_REACTION.** The credit channel. A second default by the larger listed GPU cloud, a sizeable high-yield issuer, turns a single-name event into a sector credit event and hits lower-rated credit directly.
21. **MKT_DERISK -> MKT_REACTION.** The state of markets going into the default sets how far a shock travels. It is also the main confounder of the default and the outcome: a broad sell-off raises the chance of default (via credit and funding) and independently produces a bad month for credit and shares. All nine past cases happened with functioning credit markets, so the measured record (5 contained, 2 credit stress, 2 severe) describes only the calm starting state. This link lets the outcome differ when the starting state is stressed.

No direct link NBIS_DEF -> MKT_REACTION. Three facts support leaving it out: no ordinary-day link was found from Nebius's share price to broad markets; most past defaults of comparable size were contained and their averages could not be told apart from an ordinary month; and Nebius's $14.2 billion of mostly convertible debt is small against the lower-rated credit market. The default reaches broad markets through what it changes: beliefs about AI spending (link 11, then 19) and lender behaviour toward peers (links 13 and 14, then 16 and 20). PEER_FUND has no direct link to MKT_REACTION for the same reason and because of the three-parent limit; its effect runs through CRWV_DEF.

## 3. Checks

- **All eleven nodes appear:** AI_DEMAND, MKT_DERISK, PUB_CREDIT, PRIV_CREDIT, NBIS_REV, NBIS_FUND, NBIS_DEF, AI_CAPEX_DOUBT, PEER_FUND, CRWV_DEF, MKT_REACTION.
- **Parents per node (limit three):** AI_DEMAND 0; MKT_DERISK 1; PUB_CREDIT 1; NBIS_REV 1; PRIV_CREDIT 2; NBIS_DEF 2; AI_CAPEX_DOUBT 2; NBIS_FUND 3; PEER_FUND 3; CRWV_DEF 3; MKT_REACTION 3.
- **Acyclic:** every link runs forward in this order: AI_DEMAND, MKT_DERISK, PUB_CREDIT, PRIV_CREDIT, NBIS_REV, NBIS_FUND, NBIS_DEF, AI_CAPEX_DOUBT, PEER_FUND, CRWV_DEF, MKT_REACTION.
- **MKT_REACTION has no outgoing link.**
- **Confounders handled:** AI_DEMAND (NBIS_DEF, AI_CAPEX_DOUBT, CRWV_DEF), MKT_DERISK (NBIS_DEF, MKT_REACTION), PRIV_CREDIT (NBIS_DEF, PEER_FUND), PUB_CREDIT (NBIS_DEF, CRWV_DEF).

## 4. Limits of this graph

- If CoreWeave defaults first, its effect on Nebius's funding is not represented. The graph still makes the two defaults correlated through shared causes.
- The three-parent limit forced two omissions that I judged weakest: PUB_CREDIT -> PEER_FUND and PEER_FUND -> MKT_REACTION.
- Link 1 (AI_DEMAND -> MKT_DERISK) is the least certain link. Broad de-risking has many causes outside this graph.
- No comparable AI data-centre or GPU-cloud default exists for 2025 or 2026, so the consequence links (11 to 20) rest on mechanism and on the nine older cases, not on a direct precedent.

#answer# (AI_DEMAND -> MKT_DERISK), (AI_DEMAND -> NBIS_REV), (AI_DEMAND -> PRIV_CREDIT), (MKT_DERISK -> PUB_CREDIT), (MKT_DERISK -> PRIV_CREDIT), (NBIS_REV -> NBIS_FUND), (PUB_CREDIT -> NBIS_FUND), (PRIV_CREDIT -> NBIS_FUND), (NBIS_FUND -> NBIS_DEF), (NBIS_REV -> NBIS_DEF), (NBIS_DEF -> AI_CAPEX_DOUBT), (AI_DEMAND -> AI_CAPEX_DOUBT), (NBIS_DEF -> PEER_FUND), (AI_CAPEX_DOUBT -> PEER_FUND), (PRIV_CREDIT -> PEER_FUND), (PEER_FUND -> CRWV_DEF), (AI_DEMAND -> CRWV_DEF), (PUB_CREDIT -> CRWV_DEF), (AI_CAPEX_DOUBT -> MKT_REACTION), (CRWV_DEF -> MKT_REACTION), (MKT_DERISK -> MKT_REACTION) #answer#
