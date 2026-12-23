# Stage 2: Causal Negative Debater: critique and revised graph

## Summary

The Affirmative graph gets the back half right: the default reaches broad markets through peers and expectations, not directly, and the state of markets before the default must be a parent of the reaction. I keep that part unchanged.

The front half has one structural error and two consequences of it. The link between CoreWeave's default and private credit points the wrong way, a confounder that explains their association is missing, and the contagion from CoreWeave to Nebius is routed through a market-wide node it does not fit. I change three things: reverse one edge, add one confounder edge, and swap one parent of NBIS_FUND. 19 of the 21 Affirmative edges stay.

Where I rely on knowledge that is not in the inputs file, I say so.

## Critique

### Flaw 1: CRWV_DEF -> PRIV_CREDIT has the wrong direction (principles 2 and 4)

The Affirmative gives its reason in its own words: "I direct the link this way (not PRIV_CREDIT -> CRWV_DEF) to keep the graph acyclic." Acyclicity tells you that one direction must be chosen. It does not tell you which. The choice has to rest on mechanism and timing, and both point the other way.

- Timing. A default is the end of a process. A company defaults after its lenders have stopped advancing money, not before. The Affirmative's own topological order puts CRWV_DEF ahead of PRIV_CREDIT, which says CoreWeave defaults first and private lenders pull back afterwards. For a borrower that must keep refinancing, the usual order is the reverse.
- Inconsistency inside the graph. For Nebius the Affirmative models the chain correctly: credit conditions -> NBIS_FUND -> NBIS_DEF. For CoreWeave, a company with the same business model, it models private credit as a consequence of the default. The two companies should be treated alike.
- Mechanism. The Affirmative itself writes that "CoreWeave's GPU-backed term loans are held by private credit funds and asset-backed lenders". That is a statement that private credit is CoreWeave's funding source. (My own knowledge, not in the inputs: CoreWeave's largest borrowings have been delayed-draw term loans from private credit funds, which it draws as it builds. If those lenders stop, the build-out and the refinancing stop.) So the first-order link is PRIV_CREDIT -> CRWV_DEF.
- Scope. PRIV_CREDIT is a market-wide node: private funds and asset-backed lenders pull back from new lending in general. A single company's default is a weak cause of a market-wide condition. What a CoreWeave default changes most is lenders' appetite for GPU-cloud borrowers specifically. That effect belongs on the sector-specific nodes NBIS_FUND and PEER_FUND, not on PRIV_CREDIT.

Consequence in the Affirmative graph: CRWV_DEF has only two parents (AI_DEMAND, PUB_CREDIT). A private-credit pullback, the condition most likely to push CoreWeave into default, cannot cause it.

### Flaw 2: a confounder of CRWV_DEF and PRIV_CREDIT is missing (principle 1)

The Affirmative explains the association between CoreWeave's default and the private-credit pullback by a direct link. Principle 1 asks whether a third variable drives both. One does: AI_DEMAND.

Asset-backed lenders in this sector lend against GPUs and against customer contracts. If demand for AI computing falls short, rental prices for GPUs fall, the collateral is worth less, and the lenders cut what they advance. This needs neither a broad sell-off nor a default by anyone. In the Affirmative graph AI_DEMAND can reach PRIV_CREDIT only through MKT_DERISK (a sell-off across all markets) or through CRWV_DEF (a default). The plain case, in which weak demand makes lenders cautious while broad markets are calm and nobody has yet defaulted, has no path.

So the structure should be AI_DEMAND -> PRIV_CREDIT and AI_DEMAND -> CRWV_DEF, with PRIV_CREDIT -> CRWV_DEF, in place of CRWV_DEF -> PRIV_CREDIT. (My own knowledge, not in the inputs: data-centre and GPU-backed lending has been a large share of recent private-credit and asset-backed deployment, which is why a sector shortfall matters to these lenders as a group.)

### Flaw 3: the contagion from CoreWeave to Nebius is routed through the wrong node (principle 5)

The Affirmative considered CRWV_DEF -> NBIS_FUND and routed it through PRIV_CREDIT. Principle 5 supports a mediated path only when the mediator is the real mechanism. Here it is not, for the scope reason above. If CoreWeave defaults, lenders see for the first time what GPU collateral recovers, and they stop lending to the company that most resembles it. That can happen while private credit as a whole stays open to other borrowers. The effect is sector-specific and direct: CRWV_DEF -> NBIS_FUND.

The ordinary-day evidence in the inputs is at least consistent with this. Nebius's share price "is moved by the semiconductor index and moves with CoreWeave's", while no link to the S&P 500, the Nasdaq, credit or Treasury yields was found. The Affirmative reads this as a common driver only. But the two findings are reported separately: one directed link from the semiconductor index and one association with CoreWeave. That suggests a tie between the two companies that the sector index does not fully account for, and none that runs through broad credit. I do not claim more than that; the direction is not identified.

NBIS_FUND already has three parents, so one must go. I remove NBIS_REV -> NBIS_FUND, for four reasons.

1. Its direction is ambiguous. Capital spending is about $27 billion in 2026 against revenue of about $3 billion. Plan revenue is therefore mostly revenue from capacity that is not yet built, and building it needs the funding. Funding failure -> revenue miss is at least as strong as revenue miss -> funding failure. The Affirmative acknowledges the reverse effect and sets it aside as "later than the horizon", but a default is itself a process of months.
2. Timing of the mechanism the Affirmative cites. Customer prepayments and contract-backed borrowing arrive when a contract is signed. Revenue is recognised later, when capacity is delivered. A shortfall in prepayments and a later shortfall in revenue are both effects of weak demand, not one the cause of the other. That is principle 1 again, with AI_DEMAND as the common cause.
3. The facts in the inputs. Nebius guided to the low end of its 2026 revenue range and in the same four months raised about $10 billion ($775 million in July, $5.75 billion in August, $3.5 billion in October). With markets open, a soft revenue number did not restrict its funding. The state of the funding markets and of the sector governs access more than its own revenue line does.
4. Revenue keeps its direct edge to NBIS_DEF, so it still matters for the default.

What is lost: a purely company-specific revenue miss (say the loss of one large contract) no longer reduces funding in the graph; it acts on the default only directly. I judge that smaller than the loss in the Affirmative graph, where the main funding source of CoreWeave cannot cause its default.

### Smaller points (no change to the edge, but the Judge should know)

- NBIS_REV -> NBIS_DEF: I keep the edge but the Affirmative's argument for it is overstated. It sets interest of $112.5 million against income from operations of $50.4 million. Income from operations is after depreciation, which is not a cash cost. Adjusted EBITDA was $465.8 million, about four times interest, and cash of $7.4 billion is about 16 years of interest at the current rate. A revenue miss alone does not stop Nebius paying interest. What drains cash is capital spending ($7.3 billion in the quarter, about the whole cash balance). So default comes mainly through the funding gap. Revenue belongs as a parent because it decides whether the company can survive a funding stop by cutting spending, not because it threatens interest cover by itself.
- AI_DEMAND -> MKT_DERISK: I keep it, since AI-linked companies weigh heavily in indices. But it makes AI_DEMAND the only root, and a broad sell-off has many causes unrelated to AI (rates, growth, policy). Most of the variation in MKT_DERISK should be treated as its own. Note also that the mechanism behind this edge is investors doubting AI spending, which is what AI_CAPEX_DOUBT describes. The two do not collide only because AI_CAPEX_DOUBT is read strictly as doubt that arises after the default. The Judge should hold to that reading; otherwise there is a cycle through MKT_DERISK, the credit nodes, NBIS_FUND and NBIS_DEF.
- No PUB_CREDIT -> PRIV_CREDIT link: I agree. When public markets shut, private lenders have at times stepped in, so the two are not tied by a direct link of one sign. The common causes explain their association.
- No NBIS_DEF -> MKT_REACTION link: I agree. The node is defined given the default, the direct loss is small, and the ordinary-day evidence shows no link from Nebius to broad markets. The three parents MKT_DERISK, PEER_FUND and AI_CAPEX_DOUBT are the right ones.
- No CRWV_DEF -> NBIS_DEF link: I agree. There is no cross-default; the effect runs through funding.

## Revised graph: rationale for each edge

Temporal order used (every edge runs forward in it): AI_DEMAND, MKT_DERISK, NBIS_REV, PUB_CREDIT, PRIV_CREDIT, CRWV_DEF, NBIS_FUND, NBIS_DEF, PEER_FUND, AI_CAPEX_DOUBT, MKT_REACTION.

Changed or new:

- **AI_DEMAND -> PRIV_CREDIT** (new). Weak demand lowers GPU rental prices and the value of the collateral and contracts these lenders advance against. They pull back without needing a broad sell-off or a default. This is the confounder of PRIV_CREDIT and CRWV_DEF.
- **PRIV_CREDIT -> CRWV_DEF** (reversed). Private credit and asset-backed lenders are CoreWeave's main source of build-out funding. When they pull back it cannot draw or refinance, and it defaults. Funding stops first, default follows.
- **CRWV_DEF -> NBIS_FUND** (new, replaces NBIS_REV -> NBIS_FUND). A CoreWeave default gives lenders a realised loss on GPU collateral and a precedent. They stop funding the nearest comparable company even if credit markets in general are open.

Kept from the Affirmative, with the same rationale:

- **AI_DEMAND -> MKT_DERISK.** A visible shortfall in AI demand can trigger a broad cut in risk; the rest of MKT_DERISK is exogenous.
- **AI_DEMAND -> NBIS_REV.** Nebius sells GPU computing; sector demand is the systematic driver of its revenue.
- **AI_DEMAND -> CRWV_DEF.** Same business, same customers; weak demand cuts CoreWeave's revenue and its ability to service debt.
- **MKT_DERISK -> PUB_CREDIT.** In a broad sell-off the new-issue window for high-yield bonds and convertible notes closes.
- **MKT_DERISK -> PRIV_CREDIT.** Marks, redemptions and tighter bank lines make private lenders reduce new lending.
- **PUB_CREDIT -> CRWV_DEF.** CoreWeave also issues high-yield bonds and convertible notes and must refinance them.
- **PUB_CREDIT -> NBIS_FUND.** Nebius's debt is mostly convertible notes; a shut market removes that source.
- **PRIV_CREDIT -> NBIS_FUND.** Asset-backed financing is planned to cover a large part of 2027 capital spending.
- **NBIS_FUND -> NBIS_DEF.** Cash covers about one quarter of capital spending; without new funding the company must breach commitments or restructure.
- **NBIS_REV -> NBIS_DEF.** Revenue decides whether the company can ride out a funding stop (see the corrected argument above).
- **NBIS_DEF -> PEER_FUND.** A default by a listed GPU-cloud company gives lenders a loss and a precedent.
- **PRIV_CREDIT -> PEER_FUND.** The same lenders fund the peers; if they had already pulled back, a stop is more likely. Also a confounder of NBIS_DEF and PEER_FUND.
- **CRWV_DEF -> PEER_FUND.** A second default in the sector makes lenders treat the problem as one of the model, not of one company. Also a confounder of NBIS_DEF and PEER_FUND, now through CRWV_DEF -> NBIS_FUND.
- **NBIS_DEF -> AI_CAPEX_DOUBT.** A company with named hyperscaler customers could not fund its build-out.
- **AI_DEMAND -> AI_CAPEX_DOUBT.** Confounder of NBIS_DEF and AI_CAPEX_DOUBT: a default on top of weak demand reads as fundamental, a default with sound demand reads as a financing accident.
- **PEER_FUND -> AI_CAPEX_DOUBT.** If peers cannot be funded, part of the planned spending cannot happen.
- **MKT_DERISK -> MKT_REACTION.** The state of markets going into the default; also a confounder of NBIS_DEF and MKT_REACTION. None of the nine historical cases fell in a market-wide freeze, so this is where the history is least informative.
- **PEER_FUND -> MKT_REACTION.** The credit channel: a funding stop across the sector puts a much larger stock of debt at risk than Nebius alone.
- **AI_CAPEX_DOUBT -> MKT_REACTION.** The equity channel: doubt about AI spending hits semiconductor and large technology shares.

## Checks

- All eleven nodes appear.
- Parents per node: AI_DEMAND 0; MKT_DERISK 1; NBIS_REV 1; PUB_CREDIT 1; PRIV_CREDIT 2; CRWV_DEF 3; NBIS_FUND 3; NBIS_DEF 2; PEER_FUND 3; AI_CAPEX_DOUBT 3; MKT_REACTION 3. None exceeds three.
- MKT_REACTION has no outgoing link.
- Acyclic: every edge goes forward in the order given above.
- 22 edges. Against the Affirmative graph: removed CRWV_DEF -> PRIV_CREDIT and NBIS_REV -> NBIS_FUND; added PRIV_CREDIT -> CRWV_DEF, AI_DEMAND -> PRIV_CREDIT and CRWV_DEF -> NBIS_FUND.

## Revised graph

- AI_DEMAND -> MKT_DERISK
- AI_DEMAND -> NBIS_REV
- AI_DEMAND -> PRIV_CREDIT
- AI_DEMAND -> CRWV_DEF
- MKT_DERISK -> PUB_CREDIT
- MKT_DERISK -> PRIV_CREDIT
- PUB_CREDIT -> CRWV_DEF
- PRIV_CREDIT -> CRWV_DEF
- PUB_CREDIT -> NBIS_FUND
- PRIV_CREDIT -> NBIS_FUND
- CRWV_DEF -> NBIS_FUND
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
