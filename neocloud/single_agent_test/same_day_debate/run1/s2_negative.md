# Negative: critique and revised causal graph

## 1. What I accept from the Affirmative

I keep 15 of the Affirmative's 20 edges, remove 5 and add 4. The Nebius path (AI_DEMAND -> NBIS_REV -> NBIS_FUND -> NBIS_DEF, with the credit nodes feeding NBIS_FUND), MKT_DERISK as the parent of both credit nodes, MKT_DERISK -> MKT_REACTION as the background state, and the refusal to draw NBIS_DEF -> MKT_REACTION directly are all sound. I also agree that PUB_CREDIT -> PRIV_CREDIT should stay out.

One small correction first: the Affirmative's check says "21 edges". The list has 20, and its own parent counts sum to 20. Nothing depends on it, but the constraint check was not actually run against the list.

## 2. Flaws in the Affirmative's graph

### Flaw 1. AI_CAPEX_DOUBT is placed after the default, against the evidence on which way the information flows (principle 2)

The Affirmative makes investor doubt about AI spending a consequence of the Nebius default (NBIS_DEF -> AI_CAPEX_DOUBT). Three facts in the inputs point the other way.

- On ordinary days, "Nebius's share price is moved by the semiconductor index", and no link was found from Nebius to the S&P 500, the Nasdaq, credit or Treasury yields. Nebius receives sector information; it is not a source of it. The Affirmative cites this same fact for AI_DEMAND -> NBIS_REV and then draws the belief arrow in the opposite direction.
- After the nine comparable bankruptcies, the defaulter's own sector index moved -1.3 percentage points relative to the S&P 500 on average, in a range from -20 to +10. If the filing were the news that made investors doubt the sector, the sector would fall on it. On average it did not. The doubt was already in prices when the filing came.
- The beliefs that matter for "will AI infrastructure spending continue" are set by the spenders themselves. Nebius's named customers are Microsoft and Meta, who publish their own spending plans. The failure of one of their suppliers to finance itself says something about that supplier's balance sheet and little about what the customers will spend.

There is also a logical problem with the edge AI_CAPEX_DOUBT -> MKT_REACTION when the doubt is dated after the default. A belief of investors, formed in the 21 days after the default, is observed only through the fall of AI-related shares and credit in those 21 days. That fall is part of what MKT_REACTION measures. The edge then explains the outcome by a restatement of the outcome. Dated before the default, the same node is a real state of the world that can be observed in advance and can cause things.

So AI_CAPEX_DOUBT belongs before the default, as the sector condition under which Nebius has to fund itself.

### Flaw 2. No sector-specific route to the funding failure, although the historical record says that is the usual route (principle 5, omitted pathway)

In the Affirmative's graph NBIS_FUND can turn "yes" in only two ways: Nebius's own revenue falls short, or the general credit markets shut (PUB_CREDIT, PRIV_CREDIT, both driven only by MKT_DERISK).

The inputs say: "In all 9, public credit markets were functioning in the three months before the filing. None happened during a market-wide funding freeze." Nine of nine comparable companies lost their funding while the general market was open. The route the Affirmative models in most detail (MKT_DERISK -> PUB_CREDIT -> NBIS_FUND) is the one route that never occurred in the reference class. The route that did occur, lenders refusing this sector while lending to everyone else, has no representation, because both sector nodes (AI_CAPEX_DOUBT, PEER_FUND) were pushed after the default.

Moving AI_CAPEX_DOUBT before the default (Flaw 1) and letting it reach the lenders repairs this.

### Flaw 3. The contagion claim NBIS_DEF -> PEER_FUND is confounded by the sector factor (principle 1)

The Affirmative says it controls the contagion edge for confounding by adding PUB_CREDIT and PRIV_CREDIT as parents of PEER_FUND. Those control for the general credit state. They do not control for the sector state, which is the confounder the evidence actually identifies.

The Affirmative's support for the contagion edge is that "Nebius's shares move with CoreWeave's". That finding is co-movement with no direction, found alongside the finding that Nebius is driven by the semiconductor index. The plain reading is a common driver: X3 (the AI sector outlook) -> Nebius and X3 -> CoreWeave. It is not evidence that X1 (Nebius) -> X2 (peers).

In the Affirmative's graph the only AI-specific parent of PEER_FUND is NBIS_DEF. The graph therefore asserts that, with general credit markets open, lenders to GPU-cloud companies take no account of AI demand or the AI spending outlook unless Nebius defaults. Whenever peers lose funding in an open market, the graph is forced to credit all of it to the Nebius default. Lenders to this business model lend against GPUs and contracts whose value depends directly on the AI spending outlook; they do not wait for a default to look at it. PEER_FUND needs a sector parent, and with it the contagion edge keeps only the part that is truly due to the default.

### Flaw 4. AI_DEMAND -> MKT_DERISK skips a mediator that is in V (principle 5)

The Affirmative calls this its weakest edge. It is weak because a shortfall in demand for computing does not sell shares; investors do, once they conclude that the spending built on that demand will not continue. That conclusion is the node AI_CAPEX_DOUBT. The correct structure is AI_DEMAND -> AI_CAPEX_DOUBT -> MKT_DERISK. The Affirmative could not draw it because it had dated AI_CAPEX_DOUBT after the default, where an edge to MKT_DERISK would close a cycle through PUB_CREDIT, NBIS_FUND and NBIS_DEF. The misplacement in Flaw 1 is what forced the shortcut.

### Flaw 5. PUB_CREDIT and PRIV_CREDIT are structural twins

In the Affirmative's graph the two credit nodes have the same single parent (MKT_DERISK) and the same two children (NBIS_FUND, PEER_FUND). The graph treats them as two readings of one variable, yet they use two of the three parent slots in both NBIS_FUND and PEER_FUND. Those slots are the reason no sector parent could be fitted (Flaws 2 and 3). The two nodes should differ in what drives them, and they do in reality: asset-backed and private lenders hold the AI infrastructure loans directly, while the high-yield and convertible markets serve all lower-rated borrowers.

### Flaw 6. Two pieces of reasoning that do not hold, on edges I nevertheless keep

- **NBIS_REV -> NBIS_DEF.** The Affirmative argues that interest expense ($112.5 million) exceeds income from operations ($50.4 million), "so coverage from operations is already below one". Income from operations is after depreciation, which is not a cash cost. Adjusted EBITDA was $465.8 million, about four times the interest, and cash was $7.4 billion. A revenue shortfall does not by itself cause a missed payment within the horizon. The edge is still right, for a different reason: it is an interaction with NBIS_FUND. A company denied funding but with revenue on plan can cut capital spending and live on its cash and its earnings; a company denied funding whose contracted revenue has also failed cannot, and its secured facilities are sized on that revenue. The probabilities on this edge should be set with that reading, not with "coverage below one".
- **Direction between the two defaults.** The Affirmative writes that "the question fixes the Nebius default as the starting point". The question fixes the Nebius default as the event we condition on. That is not the same as the causal starting point, and it gives no reason for a direction. I keep CRWV_DEF after NBIS_DEF only because V needs a place for the second default as an outcome, and because the common cause (AI_DEMAND) is a parent. Both graphs share a limit here: a CoreWeave default caused by a Nebius default would have to happen within the same 21 trading days to affect MKT_REACTION, which is fast. The probability of CRWV_DEF given only PEER_FUND should therefore be set low; most of its weight comes from AI_DEMAND.

### Flaw 7. The mechanical channel to broad markets was dropped in favour of the belief channel

The Affirmative leaves out PEER_FUND -> MKT_REACTION and routes it through AI_CAPEX_DOUBT. Its own text for PEER_FUND -> AI_CAPEX_DOUBT states the stronger mechanism: if lenders stop, "the spending cannot take place at the planned pace". That is a cut in orders to the suppliers (NVIDIA is the named one) and a repricing of every loan and note secured on the same kind of collateral. It acts on prices within days and needs no intermediate belief node. Once AI_CAPEX_DOUBT is correctly dated before the default, PEER_FUND is the node that carries the default's effect to broad markets, and it needs the direct edge.

## 3. The revised graph

### Time order

**Before the default, sector and market conditions:** AI_DEMAND, AI_CAPEX_DOUBT, MKT_DERISK, PUB_CREDIT, PRIV_CREDIT
**Before the default, Nebius's own path:** NBIS_REV, NBIS_FUND
**The event:** NBIS_DEF
**After the default:** PEER_FUND, CRWV_DEF, MKT_REACTION

Topological order: AI_DEMAND, AI_CAPEX_DOUBT, NBIS_REV, MKT_DERISK, PUB_CREDIT, PRIV_CREDIT, NBIS_FUND, NBIS_DEF, PEER_FUND, CRWV_DEF, MKT_REACTION. Every edge runs forward in this order, so there is no cycle.

### Edges and reasons

**AI_DEMAND -> AI_CAPEX_DOUBT.** (kept) Demand short of expectations makes investors doubt the spending plans built on those expectations.

**AI_DEMAND -> NBIS_REV.** (kept) Sector demand sets Nebius's utilisation, prices and contract signings.

**AI_CAPEX_DOUBT -> MKT_DERISK.** (new; replaces AI_DEMAND -> MKT_DERISK) AI-related companies are a large part of share-index value and of recent debt issuance. Investors cut risk broadly when they doubt that AI spending will continue, and this is how a demand shortfall reaches broad markets. Other causes of a broad sell-off (rates, growth, policy) are outside V and stay in the unexplained part of MKT_DERISK, as in the Affirmative's graph.

**MKT_DERISK -> PUB_CREDIT** and **MKT_DERISK -> PRIV_CREDIT.** (kept) Issuance windows close and lenders' own funding tightens in a broad sell-off.

**AI_CAPEX_DOUBT -> PRIV_CREDIT.** (new) This is the sector-specific route that Flaw 2 found missing. Asset-backed and private lenders are the ones financing this build-out: Nebius alone expects customer prepayments and asset-backed financing to cover 75 to 85% of $40 to 45 billion in 2027, roughly $30 to 38 billion from one borrower in one year. Their collateral is GPUs and data-centre contracts, whose value is the AI spending outlook. When that outlook is doubted they stop adding to the exposure, while the high-yield market for ordinary borrowers stays open. This matches the record of 9 of 9 comparable defaults occurring with public markets functioning. It also ends the twin problem: PRIV_CREDIT now has a cause that PUB_CREDIT lacks. The Affirmative rejected a similar edge on the ground that PRIV_CREDIT is "general". The node is defined as these lenders pulling back from new lending, and at the scale above the AI book is large enough to cause that.

**NBIS_REV -> NBIS_FUND, PUB_CREDIT -> NBIS_FUND, PRIV_CREDIT -> NBIS_FUND.** (kept) One parent per funding source: contracted revenue (prepayments, sizing of asset-backed loans), public convertible and high-yield markets, private and asset-backed lenders. Sector doubt now reaches NBIS_FUND through PRIV_CREDIT, and through MKT_DERISK to both credit nodes.

**NBIS_FUND -> NBIS_DEF** and **NBIS_REV -> NBIS_DEF.** (kept; second one with the corrected reasoning in Flaw 6)

**NBIS_DEF -> PEER_FUND.** (kept) The default gives lenders something they did not have before: a realised loss and a first recovery value on this kind of collateral. That is hard information, not sentiment, and is the genuine contagion step.

**AI_CAPEX_DOUBT -> PEER_FUND.** (new) The confounder control that Flaw 3 found missing. Lenders who doubt AI spending stop funding GPU-cloud companies with or without a Nebius default. With this parent, NBIS_DEF -> PEER_FUND is credited only with what the default adds.

**PRIV_CREDIT -> PEER_FUND.** (kept) The general state of the lenders who fund this business model.

**PEER_FUND -> CRWV_DEF** and **AI_DEMAND -> CRWV_DEF.** (kept) Contagion through lenders, and the common cause of both defaults.

**MKT_DERISK -> MKT_REACTION.** (kept) The market state going into the default.

**PEER_FUND -> MKT_REACTION.** (new; replaces AI_CAPEX_DOUBT -> MKT_REACTION) The channel by which a default too small to matter by its own debt reaches broad markets: funding stops, the sector's spending is cut, suppliers and all similar credit reprice (Flaw 7).

**CRWV_DEF -> MKT_REACTION.** (kept) A second default turns a single-name event into a sector event and separates "credit stress" from "severe".

### What I removed and what it costs

- **NBIS_DEF -> AI_CAPEX_DOUBT** and **PEER_FUND -> AI_CAPEX_DOUBT.** Removed because the node is now dated before the default. Cost: the part of investor doubt that the default itself adds is no longer a separate node. It is carried by PEER_FUND (lenders acting on it) and by MKT_REACTION (investors acting on it). In the comparable cases that part was small on average (-1.3 points on the sector index).
- **AI_DEMAND -> MKT_DERISK.** Replaced by the path through AI_CAPEX_DOUBT.
- **AI_CAPEX_DOUBT -> MKT_REACTION.** Its effect now runs through MKT_DERISK (before) and PEER_FUND (after). A direct edge would need a fourth parent.
- **PUB_CREDIT -> PEER_FUND.** Removed to free the slot for the sector parent. Cost: a shutdown of public markets reaches peers only through its shared cause with PRIV_CREDIT (MKT_DERISK). I accept this because the lenders in PEER_FUND's definition are mainly the asset-backed and private ones, and because the sector parent removes a larger error than this edge's absence creates.

### What the two graphs say differently

| Statement | Affirmative | Negative |
|---|---|---|
| Can Nebius lose funding for sector reasons while public markets are open and its own revenue is on plan? | No | Yes, through AI_CAPEX_DOUBT -> PRIV_CREDIT |
| With credit markets open, can peers lose funding without a Nebius default? | No | Yes, through AI_CAPEX_DOUBT |
| Is investor doubt about AI spending a cause or a result of the default? | Result | Cause (the result is carried by PEER_FUND and MKT_REACTION) |
| How does the default reach broad markets? | Belief (AI_CAPEX_DOUBT), second default | Funding stop at peers (PEER_FUND), second default |

The first two rows can be checked against the inputs: nine of nine comparable defaults happened with public markets open.

## 4. Checks against the constraints

- All eleven nodes appear, by their exact names.
- Parents per node: AI_DEMAND 0; AI_CAPEX_DOUBT 1; NBIS_REV 1; MKT_DERISK 1; PUB_CREDIT 1; PRIV_CREDIT 2; NBIS_FUND 3; NBIS_DEF 2; PEER_FUND 3; CRWV_DEF 2; MKT_REACTION 3. Sum 19. None exceeds three.
- MKT_REACTION has no outgoing edge.
- Acyclic: every edge runs forward in the topological order given in section 3.
- 19 edges, counted against the list below.

## 5. The revised graph

- AI_DEMAND -> AI_CAPEX_DOUBT
- AI_DEMAND -> NBIS_REV
- AI_CAPEX_DOUBT -> MKT_DERISK
- MKT_DERISK -> PUB_CREDIT
- MKT_DERISK -> PRIV_CREDIT
- AI_CAPEX_DOUBT -> PRIV_CREDIT
- NBIS_REV -> NBIS_FUND
- PUB_CREDIT -> NBIS_FUND
- PRIV_CREDIT -> NBIS_FUND
- NBIS_FUND -> NBIS_DEF
- NBIS_REV -> NBIS_DEF
- NBIS_DEF -> PEER_FUND
- AI_CAPEX_DOUBT -> PEER_FUND
- PRIV_CREDIT -> PEER_FUND
- PEER_FUND -> CRWV_DEF
- AI_DEMAND -> CRWV_DEF
- MKT_DERISK -> MKT_REACTION
- PEER_FUND -> MKT_REACTION
- CRWV_DEF -> MKT_REACTION
