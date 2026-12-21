I propose **FCI**.

## What the dataset looks like

- 14 variables, 430 observations, all continuous: same-day close-to-close changes in two neocloud stocks, NVDA, three equity indices, two credit funds, gold, oil, the dollar, the VIX and two Treasury yields.
- Every variable is a market price reacting within the same day to things that are not in the table: macro data releases, Fed communication, AI-capex and earnings news, general risk appetite, market-wide liquidity and positioning.
- Daily returns are heavy-tailed and their volatility clusters in time.
- The three indices overlap by construction: NVDA is a constituent of SOX, NASDAQ and SP500, and SOX members sit inside NASDAQ and SP500.
- The yield changes in the sample are whole basis points (0.0, -1.0, -3.0), so those two columns are coarsely rounded.

## Why FCI fits best

1. **Causal sufficiency clearly fails, and FCI is the only candidate that does not assume it.** PC, GES, Exact Search and DirectLiNGAM all assume there are no unobserved common causes. Here the unobserved common causes are the main drivers of the data. Under that violation the other four still return a confident-looking graph, with latent co-movement turned into direct edges and arrows (for example NASDAQ -> HY, or NBIS -> CRWV). FCI returns a PAG, which separates "X causes Y" from "X and Y share a hidden cause" (bidirected edges) and from "undetermined" (circle marks).
2. **It is the least likely to overstate what daily co-movement can show.** With one day of resolution, much of the direction among these assets is genuinely not identifiable. FCI leaves those end-marks open instead of forcing an orientation.
3. **Its requirements are met by this sample.** With 14 nodes and 430 rows, FCI with the Fisher-z test runs quickly. causal-learn also offers the kernel test (KCI) as a non-parametric check on the linear-Gaussian test, which is practical at this size.
4. **It accepts background knowledge** in causal-learn, so definitional facts (such as index membership) can be imposed transparently if the Judge wants them.

## Why not the others

- **PC**: same tests and same faithfulness assumption as FCI, plus causal sufficiency. FCI is the same idea without the assumption that fails here.
- **GES**: assumes sufficiency and a linear-Gaussian BIC score. Hidden factors show up as extra, wrongly oriented edges, and the greedy search has no optimality guarantee at n = 430.
- **Exact Search**: 14 nodes is computationally feasible, so cost is not my objection. It finds the exact optimum of a BIC score that assumes sufficiency, so it is exactly optimal for the wrong model.
- **DirectLiNGAM**: the strongest rival, because returns are non-Gaussian and it would return a fully oriented DAG. But it needs mutually independent noise terms and no hidden common causes. A shared volatility regime makes the shocks of different assets dependent even when they are uncorrelated, and the latent factors add to that. Its causal ordering would then be driven by tail co-movement, not by causation. The rounded yield columns also weaken its independence measures.

## Weaknesses I accept

- The PAG will contain circle marks and fewer arrows than a DAG. I regard that as the correct amount of information, but it is less convenient downstream.
- Fisher-z assumes linear-Gaussian relations. Heavy tails make its p-values approximate, so the result should be checked across alpha (0.01 and 0.05) and against KCI.
- The index overlap creates near-deterministic relations that can violate faithfulness, so some edges among NVDA, SOX, NASDAQ and SP500 may be removed wrongly. This affects every candidate, not only FCI.
- The 430 rows are treated as independent draws, and the markets do not all close at the same time of day. Both are approximations for every candidate.

#answer# FCI #answer#
