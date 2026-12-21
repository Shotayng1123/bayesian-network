# Graph G1, as given to the agents in stage 5

Produced by code (`src/discover.py`), causal-learn default settings, on the
daily table (363 rows).

## How to read the marks
- `A --> B`: A is a cause of B (given the method's assumptions).
- `A <-> B`: neither causes the other; a hidden common cause is indicated.
- `A o-> B`: B does not cause A; whether A causes B or they share a hidden
  cause is undetermined.
- `-`: no link found by that method.

The primary graph is FCI (chosen in stage 3). DirectLiNGAM is the
cross-check. Where they disagree, the disagreement is reported, not resolved.
The last two columns count how many of the five candidate algorithms (PC,
FCI, GES, DirectLiNGAM, Exact Search) found any link between the pair, on
daily data and on weekly data (89 rows).

| Pair | FCI (primary) | DirectLiNGAM (cross-check) | Daily: found by n of 5 algorithms | Weekly: n of 5 |
|---|---|---|---|---|
| CRWV / NBIS | NBIS --> CRWV | NBIS --> CRWV | 5 | 5 |
| GOLD / USD | GOLD <-> USD | GOLD --> USD | 5 | 5 |
| HY / IG | HY <-> IG | IG --> HY | 5 | 5 |
| HY / UST10Y | HY <-> UST10Y | UST10Y --> HY | 5 | 5 |
| IG / UST10Y | IG <-> UST10Y | UST10Y --> IG | 5 | 5 |
| IG / UST2Y | IG <-> UST2Y | IG --> UST2Y | 5 | 5 |
| NASDAQ / NVDA | NASDAQ --> NVDA | NVDA --> NASDAQ | 5 | 5 |
| NASDAQ / SP500 | SP500 --> NASDAQ | SP500 --> NASDAQ | 5 | 5 |
| NBIS / SOX | SOX --> NBIS | SOX --> NBIS | 5 | 5 |
| SP500 / VIX | SP500 --> VIX | VIX --> SP500 | 5 | 5 |
| UST10Y / UST2Y | UST2Y --> UST10Y | UST10Y --> UST2Y | 5 | 5 |
| NASDAQ / SOX | SOX --> NASDAQ | NASDAQ --> SOX | 5 | 4 |
| HY / VIX | HY <-> VIX | VIX --> HY | 5 | 3 |
| HY / SP500 | SP500 <-> HY | SP500 --> HY | 5 | 2 |
| NASDAQ / VIX | VIX --> NASDAQ | VIX --> NASDAQ | 5 | 2 |
| SOX / SP500 | SOX <-> SP500 | SP500 --> SOX | 5 | 1 |
| BRENT / USD | BRENT o-> USD | BRENT --> USD | 5 | 0 |
| GOLD / UST2Y | GOLD <-> UST2Y | UST2Y --> GOLD | 5 | 0 |
| NVDA / SOX | NVDA <-> SOX | NVDA --> SOX | 5 | 0 |
| HY / NVDA | - | NVDA --> HY | 3 | 1 |
| CRWV / NASDAQ | - | NASDAQ --> CRWV | 3 | 0 |
| NBIS / SP500 | - | SP500 --> NBIS | 3 | 0 |
| HY / UST2Y | - | UST2Y --> HY | 2 | 2 |
| NASDAQ / NBIS | - | NASDAQ --> NBIS | 2 | 1 |
| UST2Y / VIX | - | - | 2 | 1 |
| BRENT / UST10Y | - | BRENT --> UST10Y | 2 | 0 |
| HY / USD | - | HY --> USD | 2 | 0 |
| BRENT / UST2Y | - | - | 1 | 3 |
| GOLD / SP500 | - | SP500 --> GOLD | 1 | 2 |
| GOLD / HY | - | - | 1 | 1 |
| HY / NASDAQ | - | - | 1 | 1 |
| IG / NVDA | - | NVDA --> IG | 1 | 1 |
| IG / SP500 | - | SP500 --> IG | 1 | 1 |
| NASDAQ / UST10Y | - | UST10Y --> NASDAQ | 1 | 1 |
| NVDA / SP500 | - | SP500 --> NVDA | 1 | 1 |
| BRENT / NASDAQ | - | BRENT --> NASDAQ | 1 | 0 |
| BRENT / VIX | - | - | 1 | 0 |
| GOLD / IG | - | - | 1 | 0 |
| GOLD / NASDAQ | - | - | 1 | 0 |
| HY / SOX | - | - | 1 | 0 |
| NVDA / UST10Y | - | UST10Y --> NVDA | 1 | 0 |
| NVDA / VIX | - | VIX --> NVDA | 1 | 0 |
| SP500 / UST10Y | - | - | 1 | 0 |
