**Judge's evaluation**

## 1. What both debaters agree on

- Causal sufficiency fails. Macro news, risk appetite and AI-capex news drive these 14 series and none is a node.
- DirectLiNGAM is unsuitable, because shocks that share a volatility regime are uncorrelated but not independent.
- The relations are close to linear, several variables are near-collinear or overlap by construction, and daily changes are fat-tailed.
- Neither debater tested any of this on the full data. Both inferred it from the variable descriptions and five rows.

The dispute is therefore narrow: given that every candidate has a violated assumption, which one fails least badly on this dataset.

## 2. Affirmative (FCI)

Accurate:

- FCI is the only candidate that does not assume causal sufficiency, and its PAG output can represent hidden common causes.
- FCI is computationally trivial at 14 nodes, and a partial-correlation test matches near-linear relations.
- The three objections to DirectLiNGAM are correct, and the Negative accepted them.
- Section 6 states the limits of the evidence candidly.

Inaccurate or overstated:

- "The other four must force every dependence into a directed edge." PC and GES return a CPDAG that leaves some edges undirected. The substantive point survives (none of them can mark an edge as confounded), but the statement as written is wrong.
- "In FCI it appears as removed or ambiguous edges, not as confidently wrong directions." This is the weakest claim in the case. A wrongly removed edge creates an unshielded triple, FCI orients it as a collider, and the orientation rules propagate the arrowheads. The Negative's rebuttal on this point is correct.
- "The optimality guarantee buys nothing." It still removes search error, which is a real source of error for GES at 430 rows.

Gap in the logic:

- The case rests on one criterion: which assumption list contains causal sufficiency. It does not show that FCI's other requirements hold here. Faithfulness and a valid independence test are both strained by index-constituent overlap, near-collinear pairs and fat tails, and the Affirmative's fix (a stricter 0.01 level) lowers power and increases wrongly removed edges.

## 3. Negative (Exact Search)

Accurate:

- If a hidden factor loads on nearly every variable, the true ancestral graph is close to complete. A correct FCI run then has almost no unshielded triples to orient and returns mostly circle marks.
- In a finite sample the opposite happens: weak partial correlations are not rejected, edges are dropped, and spurious colliders appear. FCI's bidirected and directed marks would then reflect test power, not structure.
- Constraint-based methods make irreversible yes/no decisions in sequence, and FCI makes more of them than PC.
- Feasibility: 14 × 2^13 ≈ 115,000 parent sets is correct, and causal-learn's exact search handles it. The super-graph and maximum-parents options exist as described.
- Exact Search returns the globally best BIC-scoring DAG, so it has no search error and no order dependence, and it dominates GES at this size.
- Section 4 states the proposal's own limits candidly, including the violated sufficiency assumption and identification only up to the Markov equivalence class.

Inaccurate or overstated:

- "FCI is built for sparse hidden confounding." FCI makes no formal sparsity assumption. What is true is that its informativeness and finite-sample accuracy degrade when confounding is pervasive.
- The faithfulness and collinearity critique is applied unevenly. Near-deterministic index relations also make the BIC ranking of near-equivalent parent sets unstable, and score-based consistency needs its own faithfulness-type condition. The Negative concedes fat tails ("less exposed, not immune") but not this.
- "No significance level to tune" is true, but the BIC penalty plays the same role implicitly.

Gap in the logic:

- The Negative criticises a correct FCI output for saying little beyond "everything is related", then proposes to label every Exact Search edge as "conditional dependence that may reflect a shared hidden driver". That caveat reduces its own output to much the same level of causal content. Its real advantage is therefore in the reliability of the adjacencies, not in the directions.
- Point (e), that a PAG is hard to fit or simulate, concerns later use and not suitability for the data. I give it little weight.

## 4. Weighing

| Criterion | FCI | Exact Search |
|---|---|---|
| Handles hidden common causes in principle | Yes | No |
| That benefit is realisable under a pervasive factor, 430 rows | Doubtful: correct output is mostly circles, finite-sample output has spurious arrowheads | Not applicable |
| Reliability of adjacencies | Depends on a chain of irreversible tests with uncontrolled size | Globally optimal for the score, no cascade |
| Reliability of directions | Poor | Poor (only compelled edges, and those are also exposed to confounding) |
| Fit to near-linear, weighted-sum relations | Good (Fisher-z) | Good (linear-Gaussian BIC) |
| Robustness to fat tails and near-collinearity | Weak | Weak, somewhat less exposed |
| Failure mode | Marks that look like confounding evidence but reflect test power | Edges that stand in for shared exposure, simple to caveat |

- The Affirmative identified the correct deciding property of the data but did not show that FCI can exploit it here. Its defence of FCI's failure mode was factually wrong, and that defence carried the claim that FCI is the safer choice.
- The Negative accepted the diagnosis, and showed with accurate mechanisms that FCI's distinctive benefit is largely unavailable under pervasive confounding at this sample size, while its costs remain.
- The Negative's own proposal violates causal sufficiency, as it admits. Its directions deserve no more trust than FCI's. Its adjacencies are more reliable, because they come from one global optimisation and not from a sequence of tests.

On factual accuracy and logical rigour the Negative's case is the stronger one, by a moderate margin. The decision carries the Negative's own conditions: read only compelled edges as oriented, and treat every edge as a conditional dependence that may reflect an unmeasured common driver.

#answer# Exact Search #answer#
