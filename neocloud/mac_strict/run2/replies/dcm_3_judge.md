**Judge's evaluation**

**1. What both sides agree on**

- The data are 14 continuous same-day changes over 430 rows.
- The variables share unobserved drivers (macro news, risk appetite, AI-capex news), so causal sufficiency does not hold.
- PC is dominated by FCI, and GES adds nothing over Exact Search at 14 nodes.
- DirectLiNGAM was rejected by the Affirmative and not defended by the Negative.

The decision is therefore between FCI and Exact Search.

**2. The Affirmative's case for FCI**

Accurate:
- FCI is the only one of the five candidates that is sound when hidden common causes exist. PC, GES, Exact Search and DirectLiNGAM all assume there are none.
- The description of the PAG marks (`->`, `<->`, circle) is correct.
- Fisher-Z works on correlations, so mixing percent, points and basis points is not a problem.
- The reasons given against DirectLiNGAM are correct: it needs no hidden confounders and independent noise terms, and common volatility on stress days breaks the second.
- The concessions are candid: a PAG leaves endpoints undecided, and the tests lose power in the collinear equity block.

Weak:
- The 2026-10-22 row is offered as direct evidence of a hidden shock. The Negative is right that one row cannot separate a hidden common cause from a chain among measured variables. The claim of hidden confounding survives only because the Negative concedes it on economic grounds.
- "A dense graph of spurious edges" for Exact Search is asserted without argument, and the opening leaves the impression that FCI would avoid those edges. It would not: FCI's advantage is in the endpoint marks, not in the number of adjacencies.

**3. The Negative's case for Exact Search**

Accurate:
- A hidden factor that moves most variables leaves them dependent given every measured subset, so FCI keeps those adjacencies as well (2.1). This is the Negative's strongest point and it corrects the Affirmative.
- FCI makes many chained test decisions, including the extra Possible-D-SEP round, and early errors propagate (2.4).
- Heavy tails weaken Fisher-Z, and FCI's guarantee is an asymptotic one (2.4, 2.5).
- Exact Search is feasible at 14 nodes, returns the global optimum of the score, and the BIC penalty is stated correctly.
- Gaussian BIC depends only on second moments, so it stays usable for linear structure under non-Gaussian noise.

Flawed:
- **Internal contradiction on density.** Section 2.1 says the hidden factor keeps the equity block near-complete under FCI. Section 2.4 says FCI's tests will drop edges in that same block. Section 3 says BIC's penalty will prevent a dense graph, while section 4 concedes Exact Search draws a direct edge wherever a hidden factor is the real cause. If the dependence survives every conditioning set, a consistent score keeps the edge too. The Negative cannot have a dense, uninformative FCI graph and a sparse, informative Exact Search graph from the same dependence structure.
- **The asymptotic argument is one-sided.** FCI's guarantee is asymptotic, but so is BIC's consistency, and BIC's also requires causal sufficiency, which the Negative has conceded fails. FCI is inefficient at n = 430 under assumptions that hold. Exact Search is exact for a model class that both debaters agree is wrong, and more data would not fix that.
- **Orientation is not defended.** The Negative says the difference is "the label on the edge, not the edge count". In causal discovery the label is the result. Under hidden confounding the directed edges of the best-scoring DAG can be artefacts, and Exact Search prints them as plain arrows with no warning. The Negative's own instruction to read its edges as "dependence not explained by the other 13 variables" withdraws the causal reading from the output.
- **Index nesting is overstated.** NVDA is in SOX, NASDAQ and SP500, so some direct links are real. But SOX is not a subset of the Nasdaq Composite, and the Nasdaq Composite is not a subset of the S&P 500. None of the 14 variables is a deterministic function of the others, so the relations are strongly collinear, not near-deterministic. Strong collinearity also hurts a linear-Gaussian score, which the Negative does not mention.
- **Unsupported claim.** "FCI is as likely to report them as `<->` or `o->`" is given without reasoning.
- **Refinements do not discriminate.** Bootstrap edge frequencies can be computed for FCI just as well, so they are not an argument for Exact Search. The statement that the output is "reported as its Markov equivalence class" describes a post-processing step, not what the search returns.

**4. Weighing**

- The one property of the dataset that both sides accept, and that separates the candidates, is hidden common causes. Only FCI's assumptions are compatible with it.
- The Negative's valid objections are about how much FCI will be able to conclude from 430 collinear, heavy-tailed rows. They show FCI's output may be sparse in orientations. They do not show that Exact Search's orientations can be trusted.
- An undecided mark is a correct statement of what the data cannot identify. A directed edge produced under a violated assumption is an incorrect statement. On factual accuracy and logical rigour, the first is the better failure mode.
- The Affirmative's case has a weak piece of evidence and one overstatement. The Negative's case has a contradiction at its centre and concedes away the causal meaning of its own output.

This is a close decision on practical grounds, and the Negative's warnings should travel with the result: FCI's circle endpoints must be read as undetermined, the equity block will be the least reliable part of the graph, and the choice of independence test and significance level will matter at this sample size.

#answer# FCI #answer#
