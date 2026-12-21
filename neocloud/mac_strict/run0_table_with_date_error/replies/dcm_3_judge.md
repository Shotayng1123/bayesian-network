**Evaluation by the Causal Judge**

I assessed each claim for factual accuracy and for whether the conclusion follows from it. I read only the inputs file and the two debaters' replies.

**1. The Affirmative's case for DirectLiNGAM**

Claims that are accurate:

- The data are continuous, and daily changes in market prices are generally fat-tailed. A linear model is a reasonable approximation for same-day returns.
- With the default Fisher-Z test and Gaussian BIC score, PC, GES and Exact Search return an equivalence class (a CPDAG), not a single DAG. Exact Search is feasible at 14 variables.
- DirectLiNGAM returns one fully directed graph with edge coefficients, and causal-learn's implementation accepts a prior-knowledge matrix.
- The four weaknesses listed in the Affirmative's section 4 are stated fairly, including the concession that causal sufficiency does not hold.

Claims that are inaccurate or overstated:

- *"Fat tails are a violation" for the correlation-based methods.* Overstated. In a linear system, a missing connection implies a zero partial correlation whatever the noise distribution. Fat tails make the Fisher-Z test level less accurate; they do not break the method's logic. The Negative's correction is right.
- *Determinism as an advantage.* PC, FCI, Exact Search and GES are also deterministic and have no starting points or step size. This does not distinguish DirectLiNGAM from the others.
- *"No significance level to tune".* Narrowly true, but the result depends on the choice of independence measure and on the penalised regression used for pruning. The Negative's correction is right.
- *Rounding of the yields "affects every candidate equally".* Not right. Rounding changes the shape of a distribution more than it changes correlations, so it bears more on a method that reads shape. The size of the effect is probably modest, but the claim of equal effect is wrong.
- *"363 observations is adequate".* Supported for correlations and regressions. Not supported for reading direction from higher-order dependence, which needs more data and is sensitive to a few extreme days.
- *The proposed check.* A normality test on the observed variables is a useful first check (if the data were Gaussian, DirectLiNGAM would have nothing to work with), but it does not test the assumption that matters most, which is that the noise terms are independent of each other.

Logical weakness:

- The Affirmative concedes that hidden common causes exist, and defends the choice by saying SP500, VIX, UST10Y and USD partly stand in for them. Those nodes are effects of the hidden drivers, not the drivers themselves. Including them does not restore causal sufficiency. The defence does not answer the objection it is meant to answer.
- The statement that FCI's output would be "largely uninformative" is a forecast, not a demonstrated result.

**2. The Negative's case for FCI**

Claims that are accurate:

- FCI is the only one of the five candidates that does not assume causal sufficiency. Both debaters agree that assumption fails here.
- DirectLiNGAM requires non-Gaussian noise terms that are mutually independent. Shared volatility regimes make shocks to different variables large on the same days. Such shocks can be uncorrelated and still dependent, which violates the assumption DirectLiNGAM uses to find the ordering. This is the strongest technical point in the debate, and the Affirmative's reply did not anticipate it.
- DirectLiNGAM always returns a complete ordering, whether or not the data support one, and it has no output that means "undetermined". Its ordering is built step by step, so an early error is carried forward.
- Near-collinearity (NASDAQ with SP500, UST2Y with UST10Y) harms DirectLiNGAM as well as the constraint-based methods.
- FCI's output separates a directed relation, a shared hidden cause, and an undetermined mark. causal-learn's FCI accepts background knowledge.
- The Negative's own list of weaknesses (low test power with large conditioning sets, near-violations of faithfulness, acyclicity, non-synchronous closes for Brent and gold) is accurate.

Claims that are overstated or unverified:

- *The normality test "tests the wrong thing".* Partly overstated. It tests a necessary condition and misses the more important one. See above.
- *"A → B" read as "A causes B".* Slightly loose. In FCI's output a directed edge means A is a cause of B, possibly through other variables, and it does not by itself rule out an additional hidden common cause.
- *NBIS ↔ CRWV.* FCI can produce this mark, but only if the data supply arrowheads at both ends. It may instead return an undetermined edge. The Negative said "can", which is correct, but the example should not be read as a prediction.
- *The early-April 2025 sell-off.* The event is real. The inputs do not show whether those days are among the 363 rows, so the claim that they dominate the tails is plausible but not verified.
- *Loosely connected nodes will give FCI enough structure to place arrowheads.* This is also a forecast. If one hidden factor touches most variables, FCI may keep many edges and leave many marks undetermined. Neither debater's forecast about the share of undetermined marks has been tested.

The reading of the five sample rows (the two neocloud stocks moving together against their sector) is offered with the right caveat and I give it little weight.

**3. Points of agreement, and one point neither debater raised**

- Both agree PC, GES and Exact Search are dominated, and I accept that. They share the causal-sufficiency assumption and do not give full orientation in return.
- Both agree that all five candidates assume no feedback within the day and independent observations, and that neither holds exactly.
- Not raised by either side: 1 April 2025 to 18 December 2026 contains, by my count, roughly 430 US trading days, while the dataset has 363 rows. Some days appear to be missing. If so, not every row is a true one-day change. This affects all candidates and does not change my decision, but it should be checked.

**4. Decision**

The debate comes down to one question: is it better to choose a method whose main assumption both sides agree is false and get an arrow on every edge, or a method whose assumptions are closer to the data and accept that some edges will be marked undetermined?

- The Affirmative's argument depends on causal sufficiency and on independent non-Gaussian noise. The first is conceded to fail. The second is undermined by shared volatility, and this was not rebutted.
- The Affirmative's remaining advantages are a fully directed graph and edge weights. These are properties of the output format. They are produced whether or not the data support them, so they are not evidence that the directions are right.
- The Negative's argument has gaps, mainly the untested forecast of how much FCI will be able to orient, but none of its central claims is factually wrong.

On accuracy and rigour the Negative's case is the stronger one. FCI is the most appropriate single algorithm for this dataset.

Limits of this choice, so that the result is read correctly:

- FCI's output is a partial ancestral graph, not a DAG, and it has no edge weights. Undetermined marks are to be expected and should be reported as such, not filled in.
- Missed edges are possible at 363 observations, particularly among the near-collinear pairs.

#answer# FCI #answer#
