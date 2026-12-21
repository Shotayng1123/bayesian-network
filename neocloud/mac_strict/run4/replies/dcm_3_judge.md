**Causal Judge: evaluation and decision**

I assessed only what the two debaters wrote, against the metadata and the five sample rows. Neither side ran anything, so every statement about what an algorithm "will" return is a prediction, and I weighed it as one. The Affirmative gave an opening only and had no chance to reply, so I tested the Negative's rebuttals myself rather than treating them as unanswered.

**1. Points both sides agree on (and which I accept)**

- Causal sufficiency does not hold. The drivers that move these 14 markets together on a given day (macro releases, rate expectations, AI-capex sentiment, risk appetite) are not among the columns.
- DirectLiNGAM is a poor fit: independent noise terms are hard to defend for daily returns that share a volatility state, and it returns a full ordering regardless.
- Same-day data limits how many edges any method can orient.
- Near-deterministic overlaps (NVDA inside SOX, NASDAQ and SP500; the two Treasury yields) strain faithfulness for every candidate.

This leaves a contest between FCI and Exact Search. PC and GES were each dismissed by both sides with reasons I find sound (PC: sufficiency assumption plus sequential tests; GES: same score as Exact Search but greedy, with no need for that at 14 nodes).

**2. The Affirmative case for FCI**

Factually accurate:
- FCI is the only one of the five candidates that is sound under latent common causes and selection bias, and its PAG separates "direct cause", "shared hidden cause" and "undetermined".
- PC, GES, Exact Search and DirectLiNGAM all assume no hidden common causes.
- causal-learn's FCI accepts Fisher-Z or KCI and accepts background knowledge.
- 14 variables and 430 rows are computationally trivial for FCI.

Weaknesses:
- "Partial correlation is reasonably robust to fat tails at n = 430" is asserted, not shown. Fisher-Z assumes Gaussian data, and the sample rows show fat tails. The Negative's criticism here is fair.
- The claim that near-collinearity "does not favour any rival" is overstated. The Negative's distinction (an unstable test verdict versus a near-tie between two parent sets) is a real difference in how the methods degrade.
- The Affirmative offers two tests and commits to neither.
- The opening describes the hidden factor as touching nearly everything but does not address what that does to the informativeness of the PAG.

**3. The Negative case for Exact Search**

Factually accurate:
- Exact Search is feasible at 14 nodes and returns the global optimum of the BIC score, with no greedy-path or test-order dependence.
- causal-learn's exact search accepts a super-graph, required edges and a parent cap.
- FCI is a chain of test decisions, and an early error can propagate through separating sets, collider orientation and the orientation rules.
- With a pervasive hidden factor, few pairs are d-separated by observed variables, so a sound PAG is dense and carries many bidirected or circle marks.

Weaknesses in logic:
- **The pervasive-confounder argument cuts against Exact Search at least as hard.** If one hidden factor sits behind all 14 variables, the correct statement for most pairs is "shared hidden cause". FCI can say that. Exact Search cannot: its model class has no way to represent it, so it must report each such dependence as a directed edge. The Negative concedes this ("I do not claim those edges are causal"). An argument that the confounding is worse than the Affirmative said is an argument for the method that can represent confounding, not for one that cannot.
- **The criticism of FCI's finite-sample behaviour is applied to one side only.** The Negative says a sparse PAG at n = 430 would rest on failures to reject. A sparse BIC-optimal DAG at n = 430 rests on the equivalent thing: edges omitted because the penalty outweighs a weak fit gain. Neither sparsity is evidence of independence. This is a shared limitation, not a differentiator.
- **Two criticisms of FCI pull in opposite directions.** Section 2 says FCI will return a dense, uninformative graph and then that it will return a sparse, misleading one. Section 3 says Fisher-Z rejects independence too often (denser graph) while low power removes edges (sparser graph). Each is possible, but together they show the Negative does not know which way FCI errs, which weakens the claim that it errs worse.
- **"A usable output" does not survive the Negative's own concessions.** The Negative concedes that (a) the surplus edges among confounded nodes are not causal, and (b) the returned DAG is one representative of a Markov equivalence class, so only compelled edges are oriented by the data. After those concessions the DAG contains arrows that are artefacts of confounding and arrows that are arbitrary, with nothing in the output marking which is which. FCI's circle and bidirected marks put that same uncertainty in the output. The Negative's remedy ("flag them in later review") is the same hand judgement it objects to when converting a PAG.
- **The format argument depends on a use the dataset description does not establish.** "If the graph is to be ... turned into a probabilistic model" is conditional. The question put to me is which algorithm fits this dataset, and the convenience of a DAG is not evidence that the DAG is right.
- "No significance level to tune" is true, but the BIC penalty is itself a fixed modelling choice, and the linear-Gaussian score is misspecified for fat-tailed returns, as the Negative concedes.

**4. Weighing**

The Negative landed three fair hits: error propagation in a test-based method, gentler degradation of a score under near-collinearity, and the Affirmative's loose treatment of Fisher-Z. These are real costs of FCI on this dataset. They are costs of degree, and each has a stated mitigation (a cap on conditioning-set depth, a conventional significance level, background knowledge for the definitional overlaps).

The Negative did not overturn the Affirmative's central claim, and in fact reinforced it: the defining property of this dataset is unmeasured common causes, and the Negative argues they are pervasive. Exact Search's failure under that property is not one of degree. It is guaranteed by its model class and concentrated exactly where the graph matters most, among the equity and credit nodes that move together. The Negative's own summary is that Exact Search's bias is "surplus edges among confounded nodes" to be corrected by hand afterwards.

Between an output that can be wrong through test error but can represent the true structure, and an output that is the exact optimum over a class of graphs both debaters agree excludes the true structure, the first is the more appropriate choice for this dataset. The Affirmative's argument is the more rigorous on the deciding question; the Negative's is the better account of FCI's practical risks, which should be carried forward as cautions when the result is read: dense or heavily circle-marked regions are expected, edge removals at larger conditioning sets are weak evidence, and adjacencies among near-duplicate columns are unreliable.

**Decision:** FCI.

#answer# FCI #answer#
