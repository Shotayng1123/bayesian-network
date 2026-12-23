# Affirmative: approach to the probabilities

## What the numbers mean
Every number is a chance over about one month. The tables describe the world
before anything is known about a Nebius default; the default is then switched
on as evidence when the network is queried. So the default itself is rare in
the tables (about 0.4% for the month overall), which fits the measured facts.

## Where measured facts set the number
- **MKT_REACTION.** The nine past defaults (5 contained, 2 credit stress,
  2 severe, all with public credit open) are an average over whatever parent
  states those episodes had, so the count cannot be pasted into a single row.
  I set the eight rows so that the network's own answer to "Nebius has
  defaulted and public credit is open" reproduces it. Result:
  0.57 / 0.25 / 0.18 against the measured 0.56 / 0.22 / 0.22. Each state is
  within one episode out of nine.
  Second check, from the definition of the states (bottom 25% and bottom 5% of
  months): with no condition at all the tables give 0.74 / 0.18 / 0.08 against
  0.75 / 0.20 / 0.05.
- **NBIS_DEF.** Cash $7.4bn, debt $14.2bn mostly convertible notes, interest
  $112.5m a quarter against adjusted EBITDA $465.8m, capital spending $7.3bn a
  quarter. Interest is covered about four times and cash equals a quarter of
  spending, so a default inside one month is unlikely even when funding fails
  (0.02; 0.05 with a revenue shortfall too).
- **NBIS_FUND.** The plan relies on prepayments and asset-backed financing for
  75 to 85% of 2027 spending, and the 2026 raises were split between the
  public convertible market and private or asset-backed lenders. So a
  private-credit pull-back (0.45 alone) weighs more than a shut public market
  (0.20 alone); both together leave almost no substitute (0.80).
- **NBIS_REV.** Guidance at the low end of the 2026 range gives a 0.15 chance
  of a shortfall even with sector demand intact.
- **PUB_CREDIT, CRWV_DEF.** Public credit was open in all nine past episodes
  and no comparable AI or GPU-cloud default was found for 2025 to 2026, so both
  have low baselines (0.01 and 0.003).
- **PEER_FUND, AI_CAPEX_DOUBT.** Nebius moves with CoreWeave on ordinary days
  (so a default reprices peers), but past defaulters' sectors moved only -1.3
  points on average against the S&P 500 and Nebius has no measured link to
  broad indices. A Nebius default alone therefore stops peer funding with
  chance 0.30 and raises spending doubt with chance 0.25: real, not automatic.

## Where the number is judgement
AI_DEMAND (0.10), MKT_DERISK, PRIV_CREDIT and the sizes inside every table
above. Each reason in the JSON says so. For tables with several parents I gave
each adverse parent its own chance of causing the outcome and combined them as
independent causes, adding a little where two causes reinforce each other
(two GPU-cloud defaults at once; both credit channels closed).

## Consistency
- No 0 or 1 anywhere.
- In every table, adding an adverse parent state raises the adverse outcome.
  For MKT_REACTION it lowers "contained" and raises "severe" in every case.
- Graph, node names, parents and row keys are unchanged from the skeleton.

## What the tables imply (computed by exact enumeration)
| Given | contained | credit stress | severe |
|---|---|---|---|
| Nothing | 0.74 | 0.18 | 0.08 |
| Nebius defaults | 0.54 | 0.26 | 0.20 |
| Nebius defaults, public credit open | 0.57 | 0.25 | 0.18 |

Given a Nebius default the tables also imply: demand shortfall 0.33, broad
sell-off beforehand 0.23, peer funding stops 0.43, doubt about AI spending
0.53, CoreWeave default 0.02.

## Weakest points, stated up front
- Nine episodes is a small sample; one episode moves a share by 11 points.
- The AI_DEMAND prior and the default chances given a funding failure have no
  measured anchor and drive how rare the default is.
- The inputs hold no CoreWeave balance-sheet figures.
