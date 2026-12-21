**Affirmative opening: the dataset calls for FCI.**

**1. What the dataset is**

- 14 continuous variables, 430 observations, each a same-day close-to-close change in a market price, yield or volatility index.
- The variables are a hand-picked slice of one market: two neocloud stocks, their GPU supplier, three equity indices, two credit funds, two commodities, the dollar, the VIX and two Treasury yields.
- Everything that moves these series together on a given day is absent from the node list: macro data releases, Fed expectations, earnings and AI-capex news, risk appetite, positioning and liquidity.

**2. The deciding property: causal sufficiency fails**

The sample rows show it directly. On 2026-10-22 NBIS fell 7.5%, CRWV 10.6%, NVDA 4.5%, SOX 7.0%, NASDAQ 2.6%, while the VIX rose 2.35 points and the 2-year and 10-year yields fell 16 and 17 basis points. One unobserved shock moved equities, volatility and rates at once.

An algorithm that assumes no hidden common causes has to explain that co-movement with direct arrows among the 14 measured variables. Those arrows would be artefacts of the missing factor. Of the five candidates, only FCI is sound when latent confounders exist. Its output, a partial ancestral graph (PAG), separates three cases the others merge:

- `X -> Y`: X is a cause of Y.
- `X <-> Y`: X and Y share a hidden common cause, and neither causes the other.
- a circle mark: the data cannot decide the endpoint.

For NBIS and CRWV, or UST2Y and UST10Y, "shared hidden driver" is the economically expected answer, and only FCI can express it.

**3. Why not the other four**

| Candidate | Why it fits worse here |
|---|---|
| PC | Uses the same conditional-independence tests as FCI but assumes causal sufficiency. On confounded data it turns hidden common causes into direct edges and can orient them wrongly. FCI is the same machinery with that assumption removed. |
| Exact Search | 14 nodes is computationally feasible, and it finds the best-scoring DAG. The score (linear-Gaussian BIC) is for a model class with no latent variables, so it is the exact optimum of a misspecified model. Marginalising a hidden factor leaves a dependence pattern no DAG over the 14 nodes represents faithfully, so the result is a dense graph of spurious edges. |
| GES | Same sufficiency and score assumptions as Exact Search, with a greedy search added. At 14 nodes it offers nothing Exact Search does not. |
| DirectLiNGAM | Daily returns are heavy-tailed, so its non-Gaussianity requirement is met. Its other requirements are not: no latent confounders, and mutually independent noise terms. Volatility clustering makes shocks dependent in scale across assets on stress days. It also always returns a complete causal ordering, so it would output a confident fully directed graph whether or not the data support one. |

**4. Practical fit**

- Scale: 14 nodes and 430 rows are well within FCI's reach in causal-learn.
- Test: Fisher-Z on correlations is unit-free, so the mix of percent, points and basis points is not a problem. Heavy tails weaken its Gaussian assumption; the kernel test (KCI) is available as a robustness check at this sample size.
- Independence across rows: daily changes are close to serially uncorrelated, so treating the 430 rows as independent draws is a reasonable approximation.
- Non-synchronous closes (Brent, gold and the dollar do not fix at the US equity close) add measurement mismatch, another reason to prefer the algorithm that claims least.

**5. Weaknesses I concede**

- A PAG is less decisive than a DAG; several endpoints will remain circles. I regard that as an accurate report of what 430 same-day observations can identify.
- The equity block (NBIS, CRWV, NVDA, SOX, NASDAQ, SP500) is strongly collinear, and NVDA is a constituent of all three indices. Conditional-independence tests lose power with large conditioning sets there, so some edges in that block may be dropped or left unoriented. PC shares this weakness; the score-based methods avoid it only by assuming away the confounding.

The dominant feature of this dataset is unobserved common drivers, and FCI is the only candidate whose guarantees survive them.

#answer# FCI #answer#
