# Stage 3: Causal Judge: evaluation and final graph

## Verdict

The Negative graph G_N is the more plausible causal structure and is the final output. It differs from the Affirmative graph G_A in three places. Two of the three changes are clearly right. The third is a trade-off forced by the three-parent limit, and I judge that the Negative chose the better side of it, though by a smaller margin.

Both graphs agree on 19 edges, and I confirm those. The decision turns only on the links around CRWV_DEF, PRIV_CREDIT and NBIS_FUND.

## Formal checks

I checked both graphs against the constraints myself, not from the debaters' own check lists.

| Check | G_A | G_N |
|---|---|---|
| All eleven nodes present, exact names | yes | yes |
| Edges | 21 | 22 |
| Largest number of parents | 3 (NBIS_FUND, PEER_FUND, AI_CAPEX_DOUBT, MKT_REACTION) | 3 (CRWV_DEF, NBIS_FUND, PEER_FUND, AI_CAPEX_DOUBT, MKT_REACTION) |
| MKT_REACTION has no outgoing link | yes | yes |
| Acyclic | yes | yes |

Order in which every edge of G_N runs forward: AI_DEMAND, MKT_DERISK, NBIS_REV, PUB_CREDIT, PRIV_CREDIT, CRWV_DEF, NBIS_FUND, NBIS_DEF, PEER_FUND, AI_CAPEX_DOUBT, MKT_REACTION.

Both graphs are valid. Neither wins or loses on form.

## Factual accuracy

Figures both debaters took from the inputs are quoted correctly. Three points on how they were used:

- **Interest cover.** The Affirmative argues for NBIS_REV -> NBIS_DEF by setting interest of $112.5 million against income from operations of $50.4 million. The numbers are right but the comparison misleads: income from operations is after depreciation. The Negative's correction holds on the inputs: adjusted EBITDA of $465.8 million is about 4.1 times interest, and cash of $7.4 billion is about 16 years of interest at the current rate. What drains cash is capital spending ($7.3 billion in the quarter). The edge stays in both graphs; the Negative's rationale for it is the accurate one.
- **Funding raised despite soft revenue.** The Negative's sum is right: $0.775 + $5.75 + $3.5 billion is about $10 billion in four months, in a year guided to the low end of the revenue range. This is weaker evidence than the Negative presents it as, because guidance at the low end of a range is not the same as revenue falling short of plan, which is what NBIS_REV means. It shows that a soft number did not block funding while markets were open; it does not show that a real miss would not.
- **Knowledge from outside the inputs.** The inputs say nothing about how CoreWeave is financed. The Affirmative states that CoreWeave is "a serial issuer of high-yield bonds and convertible notes" and that its "GPU-backed term loans are held by private credit funds and asset-backed lenders", without marking either as outside knowledge. The Negative makes similar claims and marks them. Both sets of claims are plausible and they agree with each other, so they do not decide the case, but the edges into CRWV_DEF in both graphs rest on them and not on the metadata.

## The three points in dispute

### 1. Direction between CRWV_DEF and PRIV_CREDIT. Negative is right.

G_A has CRWV_DEF -> PRIV_CREDIT. G_N has PRIV_CREDIT -> CRWV_DEF.

- **Principle 2, temporal order.** A default is the end of a funding process. A borrower that must keep refinancing defaults after lenders stop advancing, not before. G_A puts the default first.
- **The Affirmative's stated reason is not a causal reason.** It writes that it chose the direction "to keep the graph acyclic". Principle 4 requires that one direction be chosen; it gives no ground for which. The Negative's reversal is also acyclic, so the Affirmative's reason does not favour its own choice.
- **Consistency.** G_A models Nebius as credit conditions -> funding -> default, and models CoreWeave, a company with the same model, as default -> credit conditions. The Affirmative's own description of private credit as the holder of CoreWeave's term loans is a description of a funding source.
- **Scope.** PRIV_CREDIT is a market-wide condition. One company's default is a weak cause of it. The stronger effect of a CoreWeave default is on lenders' appetite for GPU-cloud borrowers in particular, which is what NBIS_FUND and PEER_FUND describe.

The Affirmative's concern is real: a CoreWeave default would feed back on lenders. But in a DAG only one direction can stand, and the first-order, earlier link is funding -> default. The feedback is kept in G_N in its sector-specific form (CRWV_DEF -> NBIS_FUND and CRWV_DEF -> PEER_FUND).

### 2. AI_DEMAND -> PRIV_CREDIT. Negative is right.

Principle 1 asks whether a third variable drives both ends of a proposed link. For CRWV_DEF and PRIV_CREDIT, AI_DEMAND does: weak demand lowers GPU rental prices and so the value of the collateral and contracts that asset-backed lenders advance against, and it cuts CoreWeave's revenue. In G_A weak demand can reach PRIV_CREDIT only through a sell-off across all markets or through a default that has already happened. The ordinary case, where lenders turn cautious on a weakening sector while broad markets are calm and nobody has defaulted, has no path. G_N supplies it.

One reservation. PRIV_CREDIT is defined as private funds and asset-backed lenders pulling back from new lending in general, not from this sector. The edge therefore needs the premise that GPU and data-centre lending is a large enough share of these lenders' business for a sector shortfall to move them as a group. That premise is the Negative's own knowledge and is not in the inputs. I accept the edge, and its strength should be set with that in mind when probabilities are assigned.

### 3. Third parent of NBIS_FUND: CRWV_DEF or NBIS_REV. Negative, narrowly.

Both graphs give NBIS_FUND the parents PUB_CREDIT and PRIV_CREDIT, which the inputs support directly (debt mostly convertible notes; asset-backed financing planned to cover a large part of 2027 capital spending). The limit leaves one more place.

For CRWV_DEF -> NBIS_FUND (G_N):

- Once point 1 is settled, G_A's mediated route CRWV_DEF -> PRIV_CREDIT -> NBIS_FUND no longer exists. Without a direct edge, a CoreWeave default would have no effect on Nebius's funding at all, and the two would be linked only by common causes. That would drop the most direct channel between the two companies.
- Principle 5 favours a mediated path only when the mediator is the real mechanism. Lenders can stop funding the closest comparable company while private credit in general stays open. The mediator in G_A was too broad for the effect it carried.
- The edge also makes CRWV_DEF a common cause of NBIS_DEF (through NBIS_FUND) and of PEER_FUND, which is the confounding that principle 1 asks to be shown.

Against the Negative's use of the price evidence: the inputs say Nebius's share price "moves with CoreWeave's". That is an association with no direction, and it is equally what a common driver would produce. It does not support CRWV_DEF -> NBIS_FUND over the Affirmative's common-cause reading. The Negative concedes that direction is not identified; I give this argument no weight either way.

For dropping NBIS_REV -> NBIS_FUND:

- The direction is contestable on the inputs. Capital spending is about $27 billion in 2026 against revenue of about $3 billion, so plan revenue is largely revenue from capacity not yet built, and building it needs the funding. Funding -> revenue is at least as strong as revenue -> funding.
- Customer prepayments, which the Affirmative cites as the mechanism, arrive at contract signing; revenue is recognised on delivery. A shortfall in each is an effect of weak demand, not one of the other.
- The systematic part of the revenue-to-funding association is still carried in G_N: AI_DEMAND reaches NBIS_FUND through PRIV_CREDIT and through CRWV_DEF.
- NBIS_REV keeps its direct edge to NBIS_DEF.

What G_N loses: a miss that is specific to Nebius (a lost contract, a delayed site) no longer reduces funding in the graph and acts on the default only directly. This is a real omission. The inputs name prepayments as a funding source, and those depend on Nebius's own sales. I weigh it as smaller than what G_A loses, which is the main funding source of CoreWeave being unable to cause CoreWeave's default, and the cross-company funding channel resting on a link with the wrong direction.

## Points on which both graphs agree, and which I confirm

- **No NBIS_DEF -> MKT_REACTION.** MKT_REACTION is defined given the default, Nebius's debt of $14.2 billion is small against the lower-rated credit market, and the ordinary-day evidence finds no link from Nebius's share price to the S&P 500, the Nasdaq, credit or Treasury yields. The default reaches broad markets through peers (PEER_FUND) and expectations (AI_CAPEX_DOUBT).
- **MKT_DERISK -> MKT_REACTION.** The state of markets before the default helps cause the default through the credit nodes and also shapes the reaction. It is a confounder and must be a parent. All nine historical cases happened with public credit functioning, so the record says least about exactly this case.
- **No PUB_CREDIT -> PRIV_CREDIT, no CRWV_DEF -> NBIS_DEF.** Common causes and the funding path explain both associations.
- **AI_CAPEX_DOUBT must be read as doubt arising after the default.** The Negative is right to flag this. The mechanism behind AI_DEMAND -> MKT_DERISK is close to what AI_CAPEX_DOUBT describes. If AI_CAPEX_DOUBT were allowed to precede the default there would be a cycle through MKT_DERISK, the credit nodes, NBIS_FUND and NBIS_DEF. The inputs fix the reading: consequences arise after the default.
- **AI_DEMAND as the only root.** Acceptable, with the caveat both debaters give: most variation in MKT_DERISK comes from causes outside this node set (rates, growth, policy) and should be treated as the node's own.

## Final graph: rationale for each edge (G_N)

1. **AI_DEMAND -> MKT_DERISK.** AI-linked companies weigh heavily in share indices and recent issuance; a visible demand shortfall can set off a broad cut in risk. Most of MKT_DERISK remains its own variation.
2. **AI_DEMAND -> NBIS_REV.** Nebius sells GPU computing; sector demand is the systematic driver of its revenue.
3. **AI_DEMAND -> PRIV_CREDIT.** Weak demand lowers the value of GPU collateral and contracts, and lenders cut advances without a sell-off or a default being needed.
4. **AI_DEMAND -> CRWV_DEF.** Same business and customers as Nebius; weak demand cuts CoreWeave's ability to service debt. Common cause of distress at both companies.
5. **MKT_DERISK -> PUB_CREDIT.** In a broad sell-off the new-issue window for high-yield bonds and convertible notes closes.
6. **MKT_DERISK -> PRIV_CREDIT.** Marks, redemptions and tighter bank lines make private lenders cut new lending. Common cause of the two credit nodes.
7. **PUB_CREDIT -> CRWV_DEF.** CoreWeave must refinance in public markets; a shut market turns weak demand into default.
8. **PRIV_CREDIT -> CRWV_DEF.** Private and asset-backed lenders fund CoreWeave's build-out; funding stops first, default follows.
9. **PUB_CREDIT -> NBIS_FUND.** Nebius's debt is mostly convertible notes; a shut market removes that source.
10. **PRIV_CREDIT -> NBIS_FUND.** Asset-backed financing is planned to cover a large part of 2027 capital spending.
11. **CRWV_DEF -> NBIS_FUND.** A CoreWeave default gives lenders a realised loss on GPU collateral and a precedent; they stop funding the closest comparable company even if credit in general is open.
12. **NBIS_FUND -> NBIS_DEF.** Cash of $7.4 billion covers about one quarter of capital spending; without new funding the company must breach commitments or restructure.
13. **NBIS_REV -> NBIS_DEF.** Revenue decides whether the company can ride out a funding stop by cutting spending. Not an interest-cover argument.
14. **NBIS_DEF -> PEER_FUND.** A default by a large listed GPU-cloud company gives lenders a loss and a precedent.
15. **PRIV_CREDIT -> PEER_FUND.** The same lenders fund the peers. Also a common cause of NBIS_DEF and PEER_FUND.
16. **CRWV_DEF -> PEER_FUND.** A second default makes lenders treat the problem as one of the model. Also a common cause of NBIS_DEF and PEER_FUND.
17. **NBIS_DEF -> AI_CAPEX_DOUBT.** A company with named hyperscaler customers could not fund its build-out.
18. **AI_DEMAND -> AI_CAPEX_DOUBT.** Common cause of NBIS_DEF and AI_CAPEX_DOUBT: a default on top of weak demand reads as fundamental, one with sound demand as a financing accident.
19. **PEER_FUND -> AI_CAPEX_DOUBT.** If peers cannot be funded, part of the planned spending cannot happen.
20. **MKT_DERISK -> MKT_REACTION.** State of markets going into the default; common cause of the default and the reaction.
21. **PEER_FUND -> MKT_REACTION.** Credit channel: a funding stop across the sector puts far more debt at risk than Nebius alone.
22. **AI_CAPEX_DOUBT -> MKT_REACTION.** Share-price channel: doubt about AI spending hits semiconductor and large technology shares.

## Limits of the final graph

- A revenue miss specific to Nebius does not reduce its funding in this graph (point 3 above).
- The feedback from a CoreWeave default onto private credit as a whole is not represented; only its sector-specific effects are.
- The edges into CRWV_DEF and the edge AI_DEMAND -> PRIV_CREDIT rest partly on knowledge about CoreWeave's and private lenders' books that is not in the inputs.

#answer# (AI_DEMAND -> MKT_DERISK), (AI_DEMAND -> NBIS_REV), (AI_DEMAND -> PRIV_CREDIT), (AI_DEMAND -> CRWV_DEF), (MKT_DERISK -> PUB_CREDIT), (MKT_DERISK -> PRIV_CREDIT), (PUB_CREDIT -> CRWV_DEF), (PRIV_CREDIT -> CRWV_DEF), (PUB_CREDIT -> NBIS_FUND), (PRIV_CREDIT -> NBIS_FUND), (CRWV_DEF -> NBIS_FUND), (NBIS_FUND -> NBIS_DEF), (NBIS_REV -> NBIS_DEF), (NBIS_DEF -> PEER_FUND), (PRIV_CREDIT -> PEER_FUND), (CRWV_DEF -> PEER_FUND), (NBIS_DEF -> AI_CAPEX_DOUBT), (AI_DEMAND -> AI_CAPEX_DOUBT), (PEER_FUND -> AI_CAPEX_DOUBT), (MKT_DERISK -> MKT_REACTION), (PEER_FUND -> MKT_REACTION), (AI_CAPEX_DOUBT -> MKT_REACTION) #answer#
