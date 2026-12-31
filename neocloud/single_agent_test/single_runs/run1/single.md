# Causal graph around a Nebius default: single-agent run

## 1. Temporal ordering of the nodes

The inputs say that causes arise before the default and consequences after it. I order the nodes in four layers. Every link in the graph points from an earlier layer to a later one, or forward within a layer, which is what makes the graph acyclic.

| Layer | Nodes | Why here |
|---|---|---|
| 1. Background conditions | AI_DEMAND, MKT_DERISK, PUB_CREDIT, PRIV_CREDIT | Sector-wide and market-wide states that exist independently of Nebius |
| 2. Nebius-specific path | NBIS_REV, NBIS_FUND, NBIS_DEF | The company's own route to default |
| 3. Contagion after the default | PEER_FUND, CRWV_DEF, AI_CAPEX_DOUBT | Reactions of lenders and investors to the default |
| 4. Outcome | MKT_REACTION | Measured over the 21 trading days after the default; no outgoing link |

Two placements needed a judgement.

**CRWV_DEF** could sit before the Nebius default (a CoreWeave default that scares Nebius's lenders) or after it (contagion). A DAG allows only one. I place it after, for three reasons:
- The question conditions on a Nebius default and asks what follows, so the forward contagion channel is the one the graph must carry.
- The metadata says Nebius's share price moves *with* CoreWeave's and is *moved by* the semiconductor index. That is the signature of common drivers, not of one company causing the other. I represent that co-movement through shared parents (AI_DEMAND directly, credit conditions through PEER_FUND), so the two defaults stay correlated in the graph even without a CoreWeave-to-Nebius link.
- Putting CRWV_DEF before would require CRWV_DEF -> NBIS_FUND, a fourth parent on NBIS_FUND, which breaks the three-parent limit unless a genuine funding channel is dropped.

The cost is stated plainly: the graph cannot express "CoreWeave fails first and that closes Nebius's funding". That scenario is covered only through the common causes.

**AI_CAPEX_DOUBT** could also arise before the default. I place it after, because AI_CAPEX_DOUBT -> MKT_DERISK -> PUB_CREDIT -> NBIS_FUND -> NBIS_DEF -> AI_CAPEX_DOUBT would be a cycle, and the link from a GPU-cloud default to doubt about AI spending is the one the question is about. The pre-default version of the same idea is carried by AI_DEMAND -> MKT_DERISK.

## 2. Links, with rationale

### Background conditions

**AI_DEMAND -> MKT_DERISK.** AI-related companies are a large share of equity indices and of recent debt issuance. A sector-wide shortfall in demand for AI computing is a plausible trigger for a broad sell-off. The metadata supports the direction: the semiconductor index moves Nebius, and nothing was found running from Nebius back to the broad market. MKT_DERISK also has causes outside the node set (macro shocks), so this link is partial, not deterministic.

**MKT_DERISK -> PUB_CREDIT.** The primary market for high-yield bonds and convertibles closes when investors are cutting risk across markets. The sell-off comes first and the closed issuance window follows.

**MKT_DERISK -> PRIV_CREDIT.** Private credit funds and asset-backed lenders rely on investor inflows and bank financing lines, both of which tighten in a broad risk-off.

**AI_DEMAND -> PRIV_CREDIT.** Asset-backed lenders to this sector lend against GPUs and customer contracts. If AI computing demand falls short, the collateral value and contract quality fall, and these lenders pull back even without a broad market sell-off. This channel does not pass through MKT_DERISK, so it is a direct link.

*Rejected: PUB_CREDIT -> PRIV_CREDIT.* The two tend to shut together, but that is explained by their common cause MKT_DERISK. In milder episodes private credit substitutes for public markets, so a direct link would have an ambiguous sign.

*Rejected: AI_DEMAND -> PUB_CREDIT.* The effect of an AI demand shortfall on the whole high-yield and convertible market runs through the broad sell-off (AI_DEMAND -> MKT_DERISK -> PUB_CREDIT).

### Nebius's path to default

**AI_DEMAND -> NBIS_REV.** Nebius sells AI computing to customers such as Microsoft and Meta. Sector demand is the common cause of revenue at Nebius and at its peers; it is the confounder behind the Nebius and CoreWeave co-movement.

**NBIS_REV -> NBIS_FUND.** The company expects customer prepayments and asset-backed financing to cover 75 to 85% of 2027 capital spending of $40 to 45 billion. Both depend on signed customer contracts: prepayments are revenue-linked, and asset-backed loans are sized on contracted cash flows. A revenue miss removes the basis for both.

**PUB_CREDIT -> NBIS_FUND.** Most of the $14.2 billion debt is convertible notes, including $5.75 billion raised in August 2026. With no credit rating found, Nebius is a lower-rated borrower by the node's definition. If that market is shut, this source is gone.

**PRIV_CREDIT -> NBIS_FUND.** The $775 million asset-backed facility and the $3.5 billion senior secured facility are the type of lending this node describes, and the 2027 plan leans on more of it.

**NBIS_FUND -> NBIS_DEF.** Cash of $7.4 billion equals about one quarter of capital spending at the current rate ($7.3 billion). Without new funding the company cannot meet its commitments, and a missed payment or distressed exchange follows.

**NBIS_REV -> NBIS_DEF.** A direct link in addition to the path through NBIS_FUND. Interest expense ($112.5 million a quarter) already exceeds income from operations ($50.4 million). If funding fails but revenue is on plan, the company can cut capital spending and service debt from adjusted EBITDA ($465.8 million a quarter). If revenue also falls short, it cannot. So revenue changes the probability of default at a given funding state.

*Rejected: MKT_DERISK, PUB_CREDIT or PRIV_CREDIT -> NBIS_DEF directly.* Market conditions cause a default only by removing funding; NBIS_FUND mediates fully.

### Contagion after the default

**NBIS_DEF -> PEER_FUND.** Lenders to GPU-cloud companies hold the same kind of collateral and the same kind of contracts. A realised loss at Nebius makes them reprice or stop lending to the others.

**PUB_CREDIT -> PEER_FUND** and **PRIV_CREDIT -> PEER_FUND.** Peers borrow in the same public and private markets. These links are needed as confounder control: shut credit markets cause both the Nebius default (through NBIS_FUND) and the peers' loss of funding. Without them, the graph would credit the Nebius default with a contagion effect that is partly a common cause.

**PEER_FUND -> CRWV_DEF.** CoreWeave is the largest peer and depends on continuous debt financing. If lenders stop funding GPU-cloud companies, it is the one most exposed to a missed payment or distressed exchange. This replaces a direct NBIS_DEF -> CRWV_DEF link: one company's default does not cause another's except through lenders' behaviour.

**AI_DEMAND -> CRWV_DEF.** Common-cause link. A sector demand shortfall hurts CoreWeave's own revenue and debt service regardless of Nebius. There is no CoreWeave revenue node, so the link is direct.

**NBIS_DEF -> AI_CAPEX_DOUBT.** Nebius plans $27 billion of capital spending in 2026 and $40 to 45 billion in 2027, mostly paid to suppliers such as NVIDIA. Its default removes that spending and signals that debt-funded AI build-out may not be financeable.

**CRWV_DEF -> AI_CAPEX_DOUBT.** A second and larger GPU-cloud default turns a company-specific event into a sector pattern, and is a much stronger signal.

**AI_DEMAND -> AI_CAPEX_DOUBT.** Confounder control. Weak AI demand is itself the main reason to doubt future spending, and it also causes the defaults. Without this link, the doubt would be attributed wholly to the defaults.

*Rejected: PEER_FUND -> AI_CAPEX_DOUBT.* Plausible, but AI_CAPEX_DOUBT already has three parents, and the effect of a peer funding stop is carried through CRWV_DEF.

### Outcome

**AI_CAPEX_DOUBT -> MKT_REACTION.** This is the equity channel. Doubt about AI infrastructure spending hits semiconductor and large technology shares, which are a large part of broad indices. It is how a default of a company with no measured link to the S&P 500 can still move it.

**CRWV_DEF -> MKT_REACTION.** This is the credit channel. Two defaults of large borrowers in one sector within the window raise loss expectations in lower-rated credit directly, which is the variable MKT_REACTION is measured on.

**MKT_DERISK -> MKT_REACTION.** Confounder control, and the most important one. Broad risk-cutting causes the default (through credit and funding) and also directly produces a bad month for credit and shares. In the nine past cases, credit markets were functioning before every filing and five of nine reactions were contained; none happened during a funding freeze. A default that arrives during a broad sell-off is a different case from those nine.

*Rejected: NBIS_DEF -> MKT_REACTION directly.* The metadata finds no link from Nebius's share price to the S&P 500, the Nasdaq, credit or Treasury yields on ordinary days, and the past cases show no reaction distinguishable from an ordinary month. The default reaches broad markets only through the mediators AI_CAPEX_DOUBT and PEER_FUND -> CRWV_DEF.

*Rejected: PEER_FUND -> MKT_REACTION.* Left out because of the three-parent limit; its effect runs through CRWV_DEF and from there to AI_CAPEX_DOUBT.

## 3. Checks

- **All eleven nodes appear:** AI_DEMAND, MKT_DERISK, PUB_CREDIT, PRIV_CREDIT, NBIS_REV, NBIS_FUND, NBIS_DEF, PEER_FUND, CRWV_DEF, AI_CAPEX_DOUBT, MKT_REACTION.
- **Parent counts:** AI_DEMAND 0; MKT_DERISK 1; PUB_CREDIT 1; PRIV_CREDIT 2; NBIS_REV 1; NBIS_FUND 3; NBIS_DEF 2; PEER_FUND 3; CRWV_DEF 2; AI_CAPEX_DOUBT 3; MKT_REACTION 3. None exceeds three.
- **Acyclic:** a valid topological order is AI_DEMAND, MKT_DERISK, PUB_CREDIT, PRIV_CREDIT, NBIS_REV, NBIS_FUND, NBIS_DEF, PEER_FUND, CRWV_DEF, AI_CAPEX_DOUBT, MKT_REACTION. Every one of the 21 links runs forward in this order.
- **MKT_REACTION** has no outgoing link.

## 4. Known weaknesses

- CoreWeave defaulting before Nebius is not represented as a cause of Nebius's funding failure (see section 1).
- PEER_FUND has a single child, CRWV_DEF. Its direct effects on doubt and on markets were dropped for the parent limit.
- MKT_DERISK has only AI_DEMAND as a parent; macro causes of a broad sell-off are outside the node set and must be carried by its conditional probabilities.

#answer# (AI_DEMAND -> MKT_DERISK), (AI_DEMAND -> NBIS_REV), (AI_DEMAND -> PRIV_CREDIT), (MKT_DERISK -> PUB_CREDIT), (MKT_DERISK -> PRIV_CREDIT), (NBIS_REV -> NBIS_FUND), (PUB_CREDIT -> NBIS_FUND), (PRIV_CREDIT -> NBIS_FUND), (NBIS_FUND -> NBIS_DEF), (NBIS_REV -> NBIS_DEF), (NBIS_DEF -> PEER_FUND), (PUB_CREDIT -> PEER_FUND), (PRIV_CREDIT -> PEER_FUND), (PEER_FUND -> CRWV_DEF), (AI_DEMAND -> CRWV_DEF), (NBIS_DEF -> AI_CAPEX_DOUBT), (CRWV_DEF -> AI_CAPEX_DOUBT), (AI_DEMAND -> AI_CAPEX_DOUBT), (AI_CAPEX_DOUBT -> MKT_REACTION), (CRWV_DEF -> MKT_REACTION), (MKT_DERISK -> MKT_REACTION) #answer#
