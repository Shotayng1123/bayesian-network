I argue for **Exact Search** instead of FCI.

## Where the Affirmative is right

- Hidden common causes exist: macro news, Fed communication, AI-capex news and risk appetite move these 14 prices on the same day.
- Within-day direction is mostly not identifiable from close-to-close changes.
- DirectLiNGAM is unsafe here, for the reasons given (dependent shocks through a shared volatility regime, rounded yield columns).

My disagreement is with the conclusion that FCI is therefore the best tool. The diagnosis is sound, but FCI does not deliver what is promised for this particular dataset.

## Flaws in the FCI proposal

1. **FCI handles sparse hidden confounding, and this confounding is pervasive.** FCI can only tell "X causes Y" from "X and Y share a hidden cause" when the hidden cause leaves conditional independencies and unshielded colliders among the observed variables. A market-wide factor that touches all 14 variables leaves almost none. The correct PAG is then close to a complete graph of circle-circle edges, which is honest and says almost nothing. So the Affirmative's first argument, the main one, buys very little here.

2. **In a finite sample, FCI's distinctive marks are its least reliable output.** FCI runs everything PC runs, plus a second round of tests over Possible-D-SEP sets, which are larger conditioning sets. With 430 rows and strongly collinear variables, that means more tests with less power and more wrongly removed edges. Bidirected edges then often come from conflicting collider decisions caused by test errors. A reader will take each bidirected edge as "hidden common cause found", when many are artefacts.

3. **The proposed safeguards do not hold up.** Fisher-z assumes Gaussian data, which the Affirmative concedes is false. KCI is offered as the check, but kernel conditional-independence tests lose power quickly as the conditioning set grows, and FCI is the candidate that uses the largest sets. Checking across alpha = 0.01 and 0.05 will produce different PAGs with no principled way to choose between them.

4. **Faithfulness failures hurt constraint-based methods most.** The Affirmative says index overlap "affects every candidate". It does not affect them equally. NVDA, SOX, NASDAQ and SP500 are near-deterministically related. A constraint-based method makes a chain of hard yes/no decisions, and one wrong removal among these four changes the separating sets and every orientation that depends on them. A score-based method compares whole graphs on fit, so a near-collinear group costs it some precision but does not cascade.

5. **The sufficiency violation is smaller than claimed.** The table already contains the standard proxies for the hidden drivers: SP500 and NASDAQ for the broad equity factor, VIX for risk appetite, UST2Y and UST10Y for rates and Fed news, USD, HY and IG for funding and credit conditions. Conditioning on them absorbs much of the common variation. Not all of it, since a proxy is not the factor itself, but the remaining violation is moderate, not dominant.

6. **The output does not match the stated object.** The input defines a causal graph over the node set V. A PAG full of circle and bidirected marks is not a graph over V that can be used directly. Someone has to convert it, and that conversion is an unstated modelling step that removes the transparency FCI was chosen for.

## Why Exact Search

1. **It is feasible and exact at this size.** With 14 nodes the search covers 2^14 = 16,384 variable subsets, which runs in seconds to minutes. The result is the global optimum of the BIC score, with no greedy path, no test ordering and no alpha. Two people running it on the same table get the same graph, which is not true of FCI across alpha values and test choices.

2. **It dominates GES and PC here.** GES optimises the same score greedily and can stop at a local optimum; there is no reason to accept that when the exact optimum is affordable. PC shares FCI's chain of hard test decisions and its sensitivity to the index overlap.

3. **Its misspecification is the same one FCI carries, with fewer consequences.** The Gaussian BIC uses second moments, the same information as Fisher-z. Heavy tails make both approximate. But the BIC is used to rank whole graphs with a built-in complexity penalty, not to produce several hundred individual p-values compared against a threshold.

4. **It is equally honest about direction when read correctly.** The optimal DAG stands for its Markov equivalence class. Converted to a CPDAG, edges whose direction the data cannot identify are left undirected. That is the same restraint the Affirmative claims for FCI's circle marks, without the unreliable bidirected edges.

5. **It accepts definitional knowledge.** causal-learn's exact search takes a `super_graph` (edges allowed) and an `include_graph` (edges required), so index-membership facts can be imposed openly if the Judge wants them.

## Weaknesses I accept

- **"Exactly optimal for the wrong model" is a fair objection.** Where hidden common causes are not absorbed by the proxies in the table, Exact Search will draw a direct edge. Its edges mean "dependence not explained by the other 13 variables", not proven direct causation.
- **It returns one DAG from an equivalence class.** Arrow directions that are not compelled across the class must not be read as causal. The result should be converted to a CPDAG before anyone interprets a direction.
- **Linear-Gaussian score on heavy-tailed data.** The fit is approximate, and a few extreme days can influence which edges enter.
- **Same-day data, different closing times, rows treated as independent.** These limits apply to every candidate, as the Affirmative says.

On balance: FCI's advantage depends on a kind of hidden confounding this dataset does not have, and it costs reliability on exactly the edges that matter. Exact Search gives a reproducible, globally optimal graph over V whose limits can be stated in one sentence.

#answer# Exact Search #answer#
