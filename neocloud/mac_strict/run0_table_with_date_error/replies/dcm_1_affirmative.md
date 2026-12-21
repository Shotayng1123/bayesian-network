**Position of the Causal Affirmative Debater: DirectLiNGAM**

I propose DirectLiNGAM. My reasoning follows from what the dataset is, what each candidate assumes, and what each candidate can actually deliver on this kind of data.

**1. What the data look like**

- 14 continuous variables, 363 observations, each a one-day change (percent, points or basis points) in a market price or yield.
- No categorical or discrete variables in the modelling sense, so a linear continuous model is the natural family. (The two Treasury yield changes are rounded to whole basis points, which is a mild coarsening that affects every candidate equally.)
- Daily changes in financial prices are a textbook case of non-Gaussian data: fat tails, occasional jumps, asymmetry. The five sample rows are consistent with that (for example NBIS moving +16.7% and -7.8% on single days against moves of around 1% in the indices), although five rows cannot prove it; the claim rests mainly on what is well established about daily returns, and it should be confirmed with a normality test on the full 363 rows before the run.
- The variables are tightly related by construction and by economics: NVDA sits inside SOX, NASDAQ and SP500; NASDAQ and SP500 overlap heavily; UST2Y and UST10Y move together; HY and IG share rate and credit exposure. The true graph is therefore dense, and many pairwise correlations will be high.
- Relationships between daily returns are well approximated as linear (this is the standard factor-model and beta view of markets).

**2. Why this points to DirectLiNGAM**

- *It uses the non-Gaussianity instead of being hurt by it.* PC, FCI (with the default Fisher-Z test), GES and Exact Search (with the default Gaussian BIC score) all treat the data as linear-Gaussian. Under that treatment, fat tails are a violation that distorts test levels and scores. DirectLiNGAM treats the same feature as the source of identification.
- *It returns a fully directed graph.* Under linear-Gaussian assumptions, PC, GES and Exact Search can only identify a Markov equivalence class (a CPDAG). In a dense graph of highly correlated returns there are few unshielded colliders, so most edges would be left undirected. A graph of the form "NBIS — CRWV — NVDA — SOX" with no arrowheads says nothing about which way a shock travels, which is the whole point of the exercise. DirectLiNGAM identifies a unique DAG and a causal ordering.
- *It gives edge weights.* The output is an adjacency matrix of linear coefficients, so each arrow comes with a signed, sized effect that can be read and checked against intuition (for example, a positive coefficient from NVDA to SOX).
- *It is direct and deterministic.* No search over starting points, no step size, no significance level to tune. It converges in a fixed number of steps and gives the same answer each time, which makes the result reproducible.
- *The sample size is adequate.* 363 observations for 14 variables is about 26 observations per variable. That is enough for the pairwise independence measures and the regressions DirectLiNGAM relies on. By contrast, constraint-based methods on a dense graph need conditional-independence tests with large conditioning sets, where 363 observations give low power and errors propagate into the orientation rules.
- *It accepts prior knowledge.* causal-learn's DirectLiNGAM takes a prior-knowledge matrix, so constraints that are beyond dispute can be imposed if the Judge wants them.

**3. Why not the others**

- *PC:* assumes no hidden common causes, as DirectLiNGAM does, but in addition discards the non-Gaussian information and returns only an equivalence class. It is also order-sensitive and fragile when variables are nearly collinear (NASDAQ and SP500, UST2Y and UST10Y), because near-collinearity produces near-violations of faithfulness.
- *FCI:* its strength is that it tolerates hidden common causes, and I concede that this dataset has them (see section 4). But its output is a PAG, and on a dense, strongly correlated system with 363 observations a large share of the edge marks will be circles, meaning "undetermined". It also relies on the same Gaussian conditional-independence tests with large conditioning sets. The result would be honest but largely uninformative about direction.
- *Exact Search:* 14 variables is within its feasible range and it is guaranteed to find the best-scoring graph, but the score is Gaussian BIC, so "best" still means "best equivalence class". It cannot orient more than PC or GES can in principle.
- *GES:* the same limitation as Exact Search, with a greedy search that is not guaranteed to reach the optimum at this sample size.

**4. Weaknesses of my own proposal, stated openly**

- *Hidden common causes.* DirectLiNGAM assumes causal sufficiency. Macro news, Fed expectations and general risk appetite move several of these variables at once and are not in the node set. This can produce spurious edges or a wrong ordering among the variables most exposed to the common factor. This is the strongest argument against my choice. My answer is that the broad factors are partly represented by nodes already in the set (SP500, VIX, UST10Y, USD), and that the alternative which handles this properly (FCI) pays for it by leaving most directions undetermined.
- *Same-day measurement.* All variables are measured close to close, so the direction found is a direction of contemporaneous dependence, and two-way feedback within the day cannot be represented by any of the five candidates, all of which assume an acyclic graph.
- *Independence over time.* Volatility clustering means the 363 rows are not strictly independent and identically distributed. This affects all five candidates.
- *Index membership.* Edges such as NVDA to SOX partly reflect index arithmetic and not only economic transmission. They should be read with that in mind.

These weaknesses mean the output should be treated as a data-driven draft to be examined, not as a final truth. With that understood, DirectLiNGAM is the candidate whose assumptions fit the data best (continuous, linear, non-Gaussian) and the only one that returns what the task needs: a single, fully directed, weighted graph.

#answer# DirectLiNGAM #answer#
