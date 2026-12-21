**Affirmative opening: the algorithm should be FCI**

I propose FCI (Fast Causal Inference). My case rests on matching each algorithm's assumptions to what this dataset actually is.

**1. What the dataset is**

- 14 continuous variables and 430 observations, each a same-day change in a financial market price, yield or index (31 March 2025 to 18 December 2026).
- The variables are a small window on a much larger system. None of the forces that move all of them together on a given day is in the node set: macro data releases, Federal Reserve expectations, general risk appetite, sentiment about AI capital spending, earnings news, fund flows.
- Several variables overlap by construction. NVDA is a constituent of SOX, NASDAQ and SP500; NASDAQ and SP500 share most of their large members; UST2Y and UST10Y sit on the same yield curve; HY and IG both carry interest-rate and credit exposure.
- The five sample rows already show fat tails (NBIS -10.2%, -9.1%, +8.8%; CRWV +13.4%) and days on which nearly everything moves together (20 January 2026: equities down, VIX up 4.2 points, gold up 3.7%).

**2. The deciding property: unmeasured common causes**

The single most important fact about this dataset is that causal sufficiency does not hold. When NBIS and CRWV fall together, the likeliest explanation is not that one causes the other but that a shared, unrecorded shock (an AI-demand headline, a financing scare for the sector) hit both. The same holds for SP500 and NASDAQ, for the two Treasury yields, and for HY and VIX.

Of the five candidates, four assume there are no hidden common causes:

- **PC** assumes causal sufficiency. With latent confounders it turns confounded pairs into direct edges and can orient them wrongly through spurious colliders.
- **GES** and **Exact Search** score DAGs over the observed variables only. A latent factor cannot be represented, so the best-scoring DAG absorbs it as a dense web of direct edges among the equity nodes. Exact Search is computationally feasible at 14 nodes, but it finds the exact optimum of the wrong model class; being exact does not help when the search space excludes the truth.
- **DirectLiNGAM** assumes linearity, acyclicity, non-Gaussian independent noise and, again, no latent confounders. It returns a complete causal order whether or not one exists.

**FCI is the only candidate designed for this situation.** It returns a Partial Ancestral Graph (PAG) that distinguishes "X causes Y" (X --> Y) from "X and Y share a hidden cause" (X <-> Y) from "the data cannot tell" (circle marks). It is sound under latent confounding and selection bias.

**3. Why not DirectLiNGAM, the strongest rival**

I expect the Negative to argue that daily returns are non-Gaussian and that DirectLiNGAM exploits this to deliver a fully oriented DAG. The non-Gaussianity is real, but the argument fails on three points:

- Its identifiability proof needs mutually independent noise terms. Financial shocks share a common volatility state (calm days and stress days hit every asset together), so the noise terms are dependent even when uncorrelated. That breaks the independence assumption directly.
- Latent confounders break it a second time. DirectLiNGAM will pick an "exogenous" variable on the basis of residual-independence measures that are distorted by the hidden market factor, and every later step in its ordering inherits that error.
- A fully oriented output is a liability here, not a strength. It gives every edge an arrow, including edges the data cannot orient. FCI's circle marks state exactly where the data are silent, which is the more useful input for any later expert review of the graph.

**4. Practical fit**

- **Sample size.** 430 observations on 14 variables is adequate for partial-correlation tests at the small conditioning-set sizes where FCI does most of its work. FCI is polynomial-time in sparse graphs and runs in seconds at this scale.
- **Test choice.** causal-learn's FCI accepts Fisher-Z (fast, and partial correlation is reasonably robust to fat tails at n = 430) or the kernel-based KCI test if non-linearity and non-Gaussianity are a concern. So FCI does not force the Gaussian assumption on us.
- **Background knowledge.** causal-learn's FCI accepts forbidden and required edges, so definitional facts (for example that a broad index does not cause a constituent's idiosyncratic move) can be supplied explicitly rather than left to chance.

**5. Limitations I concede in advance**

- The PAG will leave some edge marks unoriented. That is the honest result for same-day data, not a defect to be hidden.
- Near-deterministic overlaps (NVDA inside SOX, NASDAQ and SP500) strain the faithfulness assumption. This affects PC equally and affects the score-based and LiNGAM methods through collinearity, so it does not favour any rival.
- FCI's later conditional-independence tests, on larger conditioning sets, have lower power at n = 430. The mitigation is a standard significance level and a cap on conditioning-set depth.

**Conclusion.** The choice turns on one question: do we believe every common driver of these 14 markets is among the 14 columns? It plainly is not. FCI is the only candidate whose guarantees survive that fact, and its output tells us which links are direct, which are confounded and which are undetermined.

#answer# FCI #answer#
