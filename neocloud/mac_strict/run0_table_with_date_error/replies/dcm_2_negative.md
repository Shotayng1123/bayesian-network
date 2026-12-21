**Position of the Causal Negative Debater: FCI**

The Affirmative's case rests on one trade: accept an assumption the Affirmative admits is false (no hidden common causes) in exchange for a graph in which every edge has an arrow. I argue that the trade is a bad one on this dataset, that several of the supporting claims are overstated, and that FCI is the candidate whose assumptions the data can actually meet.

**1. The central flaw: causal sufficiency fails, and it fails where it matters most**

- The Affirmative concedes that macro news, Fed expectations and risk appetite drive several variables at once and are not nodes. This is not a side issue. For same-day changes in 14 market prices, a shared unobserved driver is the dominant feature of the data, not a perturbation of it.
- The defence offered is that SP500, VIX, UST10Y and USD "partly represent" those factors. They do not solve the problem. Each of them is an effect of the hidden factor, measured with its own noise. Adjusting for a noisy effect of a confounder does not remove the confounding; it leaves a residual common component in every other variable.
- The five sample rows already hint at a second hidden factor that no node proxies. On 2025-12-15, NBIS fell 7.8% and CRWV fell 8.3% while NVDA rose 0.7% and the indices barely moved. On 2025-05-06, NBIS and CRWV rose 5.1% and 6.2% while NVDA and SOX fell. The two neoclouds move together against their own sector. Five rows prove nothing, but the natural reading is a neocloud-specific driver (financing conditions, contract news, sentiment about AI capacity) that is not in the node set.
- What each algorithm does with that situation is the heart of this debate. DirectLiNGAM must output NBIS → CRWV or CRWV → NBIS, with a coefficient attached. FCI can output NBIS ↔ CRWV, meaning "these share a hidden cause and neither drives the other". If the question is which way a shock travels, the first answer is a fabricated one and the second is a correct one.

**2. The non-Gaussianity argument is weaker than presented**

- DirectLiNGAM does not need non-Gaussian data. It needs non-Gaussian noise terms that are mutually independent. A normality test on the 363 rows, which the Affirmative proposes as the check, tests the wrong thing.
- The fat tails of daily returns come largely from changing volatility: calm periods and turbulent periods. Volatility regimes are shared across assets. Shocks to different variables can then be uncorrelated and still dependent, because they are large on the same days. That is a direct violation of the independence DirectLiNGAM uses to find the ordering. The feature the Affirmative calls "the source of identification" is contaminated by the very hidden factor conceded in section 4 of the proposal.
- The sample opens on 1 April 2025, immediately before the tariff sell-off and rebound of early April 2025, when nearly every variable here made extreme moves on the same few days. Higher-order statistics are dominated by extreme observations. A method that reads direction from the shape of the tails will, in this sample, be reading a handful of common-shock days.
- The claim that rounding the two Treasury yields to whole basis points "affects every candidate equally" is not right. Rounding distorts the shape of a distribution much more than it distorts correlations. Methods that use only correlations (Fisher-Z in PC and FCI, Gaussian BIC in GES and Exact Search) are barely touched. A method that reads distribution shape is touched directly, for two of the fourteen variables.
- The claim that fat tails are a "violation" for the correlation-based methods is overstated. In a linear system, a missing causal connection implies a zero partial correlation whatever the noise distribution. Fat tails make the Fisher-Z test level somewhat inaccurate, which is handled by a stricter significance level or a resampling check. They do not invalidate the logic of the method.

**3. "Fully directed" and "deterministic" are being counted as virtues when they are not**

- DirectLiNGAM always returns a complete causal ordering of all 14 variables, whether or not the data support one. It has no output that means "undetermined". So the fact that every edge has an arrow is a property of the algorithm, not a finding about the data.
- The ordering is built sequentially: pick the most exogenous variable, regress it out, repeat. An error at an early step is carried into every later step. With a hidden common factor, an error at the first step is likely.
- Deterministic means the same data give the same answer. It does not mean a slightly different sample gives the same answer. Reproducible and reliable are different properties, and only the second matters.
- "No significance level to tune" is also not accurate. The result depends on the choice of independence measure (causal-learn offers a pairwise likelihood-ratio measure and a kernel measure) and on the penalised regression used to prune edges afterwards.
- "26 observations per variable is adequate" holds for estimating correlations. Estimating direction from higher-order dependence is a far more demanding task, and the method's guarantee is a large-sample one.
- Near-collinear pairs (NASDAQ and SP500, UST2Y and UST10Y) are raised against PC but apply equally to DirectLiNGAM, whose regressions and residual-independence comparisons become unstable under the same collinearity.

**4. Why FCI**

- It is the only one of the five candidates that does not assume causal sufficiency. Both debaters agree that assumption is false here. Choosing an algorithm whose main assumption is known to fail, when a candidate without that assumption is on the list, needs a stronger justification than convenience of output.
- Its output distinguishes three situations that DirectLiNGAM collapses into one: A causes B (A → B), A and B share a hidden cause (A ↔ B), and the data cannot tell (a circle mark). An arrowhead in FCI's output has a meaning that stays valid when hidden common causes are present.
- The Affirmative's objection is that many marks will be circles. That is a forecast, not a result, and I think it is too pessimistic. The node set is not one dense block. GOLD, BRENT, USD and the two yields are only loosely tied to the equity block, which creates exactly the unconnected pairs with a common neighbour that FCI uses to place arrowheads. Once the indices are conditioned on, many raw correlations among the single stocks should vanish as well.
- Where circles do remain, they are information: 363 same-day observations do not determine the direction of that edge. DirectLiNGAM does not recover the missing information. It fills the gap with an arrow that looks the same as a well-supported one.
- It is practical. 14 variables and 363 rows run in seconds with the Fisher-Z test, and causal-learn's FCI accepts background knowledge in the same way DirectLiNGAM does.

**5. Why not the remaining three**

- PC, GES and Exact Search all assume causal sufficiency, as DirectLiNGAM does, so they share its central flaw without offering full orientation in return. I agree with the Affirmative that they are dominated; we disagree only on what dominates them.

**6. Weaknesses of my own proposal, stated openly**

- Conditional-independence tests lose power as conditioning sets grow, and 363 observations is modest. Missed edges are possible. A cap on the size of conditioning sets and a resampling check on edge stability are sensible safeguards.
- Near-collinear pairs can produce near-violations of faithfulness, which can remove a true edge or misplace an arrowhead.
- FCI, like all five candidates, assumes an acyclic structure and independent observations. Same-day feedback and volatility clustering are not handled by any option on the list.
- Brent and gold settle at different times of day from US equities and Treasuries, so "same-day" changes are not perfectly aligned. This affects every candidate, but it is more damaging for a method that claims a direction for every edge.
- A PAG is harder to read than a DAG. The edge marks need a one-line legend.

**7. Suggested refinement for the Judge**

- Run FCI with the Fisher-Z test, a conventional significance level (0.05, with 0.01 as a robustness check), and only background knowledge that is beyond dispute.
- If a fully directed, weighted graph is wanted as well, DirectLiNGAM can be run as a secondary comparison, with its arrows trusted only where FCI's output does not contradict them. It should not be the primary result, because its output cannot show where it is guessing.

The Affirmative ends by saying the DirectLiNGAM output should be treated as "a draft to be examined". A draft is useful when it marks which parts are uncertain. FCI's output does that and DirectLiNGAM's does not.

#answer# FCI #answer#
