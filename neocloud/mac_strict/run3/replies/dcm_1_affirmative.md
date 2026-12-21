**Affirmative proposal: FCI (Fast Causal Inference)**

I propose FCI. Of the five candidates it is the only one whose assumptions this dataset does not plainly violate.

## 1. What the data are

- 14 continuous variables and 430 observations, each a same-day close-to-close change in a market price, index, yield or volatility level.
- All 14 are market prices reacting on the same day to the same information. None is a policy variable, a fundamental, or an intervention.
- The variables overlap by construction. NVDA is a constituent of SOX, NASDAQ and SP500. SOX members sit inside NASDAQ, and NASDAQ members inside SP500. UST2Y and UST10Y are two points on one curve. HY and IG are both priced off Treasury yields plus a credit spread.

## 2. The deciding property: unmeasured common causes

The main drivers of these 14 series are not among the 14 nodes:

- macro data releases and Federal Reserve policy expectations, which move UST2Y, UST10Y, USD, GOLD, IG, HY and equities together;
- broad risk appetite, which moves SP500, NASDAQ, HY and VIX together;
- AI-capex and GPU-demand news, which moves NBIS, CRWV, NVDA and SOX together;
- the rest of each index, meaning the hundreds of other constituents that are not nodes here.

Causal sufficiency therefore fails for this dataset, and it fails as a matter of how markets work, not as a remote possibility. That one fact sorts the candidates:

| Algorithm | Assumes no hidden common causes? | Consequence here |
|---|---|---|
| PC | Yes | Turns latent-factor co-movement into direct edges and directions between assets |
| GES | Yes | Same problem; the BIC score rewards a DAG that cannot be the true structure |
| Exact Search | Yes | Finds the globally best-scoring DAG under a wrong model class, so the optimality guarantee buys nothing |
| DirectLiNGAM | Yes | Same problem, plus a second violation (section 4) |
| **FCI** | **No** | Represents hidden confounding explicitly with bidirected and circle-marked edges |

FCI outputs a PAG (partial ancestral graph). It distinguishes "X causes Y", "X and Y share a hidden cause" and "the data cannot tell". The other four must force every dependence into a directed edge between two observed assets.

## 3. FCI is feasible at this size

- With 14 nodes, FCI's extra search over Possible-D-SEP sets is computationally trivial.
- With 430 observations, partial-correlation tests using small conditioning sets have reasonable power, at roughly 30 observations per variable.
- A linear test fits the data. Relations among returns are close to linear, and an index return is literally a weighted sum of its constituents' returns. Fisher-z is the natural choice, and causal-learn's kernel test (KCI) can serve as a robustness check on the fat tails.
- Daily changes have little serial correlation in the mean, so treating rows as independent draws is a tolerable approximation for a constraint-based method.

## 4. Why not DirectLiNGAM, the strongest rival

DirectLiNGAM is tempting because daily returns are fat-tailed and it returns a fully oriented, weighted DAG. I expect it to mislead here for three reasons:

- **Hidden confounders.** It assumes there are none, and its orientation rule depends on that.
- **Dependent shocks.** It needs the shocks to be mutually independent. Much of the non-Gaussianity in financial returns comes from volatility that rises and falls across all assets together. The shocks are then uncorrelated but not independent, which is exactly the condition its pairwise independence measure relies on.
- **False confidence.** It always returns a complete causal ordering of all 14 variables, with no signal about which orientations are unsupported.

## 5. Weaknesses I expect the Negative to raise

- **"A PAG leaves many edges unoriented."** True. Where same-day data cannot determine a direction, a circle mark reports that honestly, and a confident arrow from the other algorithms would not be better evidence.
- **"Fisher-z assumes Gaussianity."** The test stays approximately valid for linear dependence under moderate fat tails. A stricter significance level (0.01) and a KCI re-run address the remainder.
- **"Near-collinear variables make the tests unstable."** NASDAQ/SP500 and UST2Y/UST10Y will be highly correlated. This damages every candidate, the score-based ones included. In FCI it appears as removed or ambiguous edges, not as confidently wrong directions.
- **"Closing times differ across markets."** Brent, gold, the dollar and Treasuries do not close with US equities. That adds apparent same-day dependence that no candidate models, which again favours the algorithm that claims least.

## 6. Limits of my evidence

I saw only the node list, the metadata and five sample rows. Fat tails, near-linearity and collinearity are inferred from the nature of the variables, not tested on the full data. The five rows are consistent with those inferences but cannot establish them: there are single-day moves of about +15% and -13% in CRWV, and CRWV and NBIS move in opposite directions on 2026-11-12.

## Conclusion

The dataset is small enough for FCI to run comfortably, linear enough for a partial-correlation test, and dominated by unmeasured common drivers. Only FCI is built for that last property.

#answer# FCI #answer#
