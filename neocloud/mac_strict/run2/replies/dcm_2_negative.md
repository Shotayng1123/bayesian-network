**Negative reply: the Affirmative's diagnosis is right, but FCI does not deliver what it promises on this dataset. Exact Search is the better choice.**

**1. Where I agree**

- The 14 variables are continuous, same-day changes, and they share unobserved drivers (macro news, risk appetite, AI-capex news). Causal sufficiency does not hold strictly.
- PC is dominated: it has FCI's testing weaknesses and none of its latent-variable guarantees.
- GES adds nothing over Exact Search at 14 nodes.

**2. Flaws in the case for FCI**

*2.1 FCI cannot thin a graph that a pervasive hidden factor has made dense.*
The Affirmative says the other algorithms will draw spurious edges and FCI will not. That is not what FCI does. A hidden factor that moves most of the 14 variables makes them dependent given every subset of the measured variables. FCI therefore keeps those adjacencies too. Its only advantage is in the endpoint marks, and those are oriented from unshielded colliders and discriminating paths, which are rare in a dense graph. The expected output is a near-complete block with mostly circle endpoints: `o-o` between NBIS, CRWV, NVDA, SOX, NASDAQ and SP500. The Affirmative concedes this ("several endpoints will remain circles") but understates it. A graph that is mostly undecided marks gives the Judge no causal structure to use.

*2.2 The single-row evidence does not show what it is claimed to show.*
The 2026-10-22 row shows that equities, VIX and yields moved together on one day. A hidden common shock explains that. So does a chain inside the measured set, for example NVDA to SOX to NASDAQ to SP500 to VIX. One row cannot tell these apart, so it is not evidence that the direct arrows would be artefacts.

*2.3 Many of the "artefact" arrows are real.*
NVDA is a constituent of SOX, NASDAQ and SP500. SOX members sit inside NASDAQ, and NASDAQ members inside SP500. A move in NVDA changes those indices by arithmetic. These are genuine direct relations among measured variables, and a DAG states them cleanly. FCI is as likely to report them as `<->` or `o->`, which would misdescribe a mechanical link as hidden confounding.

*2.4 FCI is the candidate most exposed to the dataset's statistical weaknesses.*
- Sample size: 430 rows. FCI runs the PC skeleton search and then a second round of tests over Possible-D-SEP sets, which are larger. Each test is a separate accept-or-reject decision, and one wrong decision changes later ones. Errors compound.
- Collinearity: in the equity block the partial correlations given two or three other indices are small and noisy. The Affirmative concedes that edges will be dropped there. That block contains NBIS and CRWV, the variables the graph is about.
- Test validity: Fisher-Z assumes joint Gaussianity. Daily returns are heavy-tailed, as the Affirmative says when dismissing DirectLiNGAM. The same fact undermines the test FCI depends on. KCI is offered as a check, but at 14 variables and FCI's number of tests it is slow, and it is sensitive to kernel width at n = 430.
- Near-deterministic relations (index membership) violate faithfulness, the assumption every constraint-based orientation rule rests on.

*2.5 FCI's guarantee is asymptotic.*
"Sound under latent confounding" holds with a perfect independence oracle. With 430 heavy-tailed, collinear rows there is no such oracle, so the guarantee does not carry over to the output we would actually get.

**3. Why Exact Search**

- **Feasible and exact.** With 14 nodes the search over DAGs can be done exactly (dynamic programming or A*). The result is the global optimum of the score, so no part of the answer depends on a search heuristic or on the order of the variables.
- **One global criterion instead of hundreds of chained tests.** BIC scores the whole model at once. A weak partial correlation costs a little score; it does not trigger a cascade of wrong removals and orientations. This is the property that matters most at n = 430 with a collinear block.
- **Parsimony is built in.** BIC's penalty of (log 430)/2 per parameter removes edges that do not pay for themselves. The Affirmative's "dense graph of spurious edges" is an assertion; the penalty works against it.
- **Unit-free.** The linear-Gaussian BIC is invariant to rescaling each variable, so percent, points and basis points mix without trouble. Gaussian BIC also remains a consistent scoring rule for linear structure when the noise is non-Gaussian, so heavy tails hurt it less than they hurt the Fisher-Z p-values.
- **A usable output.** The result is a DAG, reported as its Markov equivalence class. Compelled edges are directed and reversible edges are shown as undirected, so it also declines to orient what the data cannot orient, without collapsing the whole equity block into circles.

**4. What I concede, and the refinement I propose**

- The scored model class has no hidden variables. Where a hidden factor is the real cause, Exact Search will show a direct edge between its children. Such an edge should be read as "dependence not explained by the other 13 variables", not as proof of a direct mechanism. Section 2.1 shows FCI keeps the same adjacency, so the practical difference is the label on the edge, not the edge count.
- BIC assumes linear relations. Volatility clustering and tail dependence are not modelled. No candidate models them.
- Refinement: rerun Exact Search on bootstrap resamples of the 430 rows and report how often each edge and each direction appears. That gives the stability information FCI's circle marks are meant to convey, edge by edge, and it is cheap at 14 nodes.

**5. Summary**

The Affirmative has picked the algorithm with the best assumptions on paper and the worst fit to the sample: small n, strong collinearity, heavy tails, near-deterministic index links. FCI's likely output here is a dense, mostly unoriented PAG. Exact Search uses the same data more efficiently, returns the provably best-scoring structure, and its one weakness (no explicit hidden variables) can be handled by reading its edges with care and checking them by bootstrap.

#answer# Exact Search #answer#
