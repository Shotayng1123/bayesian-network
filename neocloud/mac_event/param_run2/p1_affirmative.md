# Affirmative: approach to the probabilities

All numbers are for a horizon of about one month. The graph is unchanged; every
row of the skeleton is filled and no 0 or 1 is used.

## Where measured facts set the numbers

- **MKT_REACTION.** The anchor is the episode study: nine comparable defaults,
  all with public credit markets functioning, gave contained 5, credit stress
  2, severe 2 (0.56 / 0.22 / 0.22). That frequency is an average over the
  states of the parents, so it is not copied into any single row. Instead the
  rows are set so that the network's own answer to "Nebius defaults and public
  credit is open" comes out near it: with these numbers it is about
  0.51 / 0.27 / 0.22. The all-benign row (0.82 / 0.15 / 0.03) is slightly
  better than an ordinary month (0.75 / 0.20 / 0.05 by the definition of the
  states), in line with the finding that post-default averages cannot be told
  apart from an ordinary month.
- **PUB_CREDIT.** A shut high-yield market is rare without a broad sell-off
  (0.02): none of the nine defaults happened in a funding freeze.
- **NBIS_FUND.** The funding plan in the shareholder letter (75 to 85% of 2027
  capital spending from prepayments and asset-backed financing, the rest
  largely convertible notes) makes private credit the heavier parent (0.60
  alone) and public credit the lighter one (0.35 alone). About $10 billion
  raised in July to October 2026 sets a low baseline (0.02).
- **NBIS_DEF.** Cash of $7.4 billion against quarterly interest of $112.5
  million, and debt that is mostly convertible notes, make a default inside a
  month improbable in every row (0.001 to 0.08) and make it depend almost
  entirely on a funding failure.
- **NBIS_REV.** Guidance at the low end of the range gives a baseline shortfall
  chance of 0.20 even in a healthy sector.
- **PEER_FUND and AI_CAPEX_DOUBT.** The rows where a Nebius default is the only
  adverse parent (0.40 and 0.30) are held down by two findings: the
  defaulter's sector moved only -1.3 points relative to the market on average,
  and no link runs from Nebius's share price to broad indices on ordinary
  days. They are not lower because Nebius's price moves with CoreWeave's.
- **CRWV_DEF.** No comparable AI or GPU-cloud default was found for 2025 or
  2026, so the one-month baseline is 0.004.

## Where the numbers are judgement

AI_DEMAND (0.15), both rows of MKT_DERISK, the levels of PRIV_CREDIT, and the
split of MKT_REACTION between rows have no measured frequency behind them.
Each reason in the JSON says so and gives the argument.

## Construction rules

- Tables with several parents are built from the effect of each parent alone,
  then combined roughly as independent causes with some reinforcement.
- Direction is consistent throughout: switching any parent from "no" to "yes"
  never lowers the adverse probability. For MKT_REACTION this holds for
  P(severe), for P(credit stress or severe), and in reverse for P(contained).
  I checked this mechanically for every row.

## What the numbers imply

- Before conditioning, a Nebius default within the month has a probability of
  about 1%.
- Given a default, the most likely story is a funding failure (0.85), with a
  revenue shortfall (0.77), a sector demand shortfall (0.49) and a private
  credit pull-back (0.48) behind it. Broad de-risking is present in a third of
  cases and a shut public market in under a fifth.
- Given a default, the market reaction is contained 0.47, credit stress 0.28,
  severe 0.25. This is somewhat worse than the nine-case frequency because
  the network allows a default that arrives during a funding freeze, which
  the nine cases never did.

## Points I expect to be contested

- The three-way split inside MKT_REACTION rows rests on nine cases; each
  observed frequency carries wide uncertainty.
- AI_DEMAND at 0.15 drives much of the posterior once a default is assumed.
- The low one-month default rows for NBIS_DEF change little once the question
  conditions on a default, but their ratios (funding failure about 20 to 30
  times more likely to end in default than no funding failure) decide which
  causes the default is attributed to.
