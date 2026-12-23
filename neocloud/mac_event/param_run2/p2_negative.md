# Negative: critique of the Affirmative's probabilities

The graph is unchanged and every row of the skeleton is filled. I changed 26 of
the 55 rows and kept 29. All figures described as "implied by the network" were
computed by exact enumeration of the full joint distribution, for the
Affirmative's numbers and for mine.

## What I checked and found correct

- The Affirmative's stated implications reproduce: a Nebius default of about 1%
  a month; given a default, funding failure 0.85, revenue shortfall 0.77,
  demand shortfall 0.49, private-credit pull-back 0.48; reaction given a default
  0.47 / 0.28 / 0.25; reaction given a default with public credit open
  0.51 / 0.27 / 0.22.
- Its direction rule holds in every table: no adverse parent ever lowers an
  adverse outcome.
- Its method for MKT_REACTION is right: the nine-case frequency is an average
  over parent states, so it should come out of the network, not be copied into
  a row.

## Where the numbers are flawed

**1. The network contradicts the nine-case fact about what precedes a default.**
In all nine comparable defaults, lower-rated credit had not had a bad quarter
before the filing, and none happened in a funding freeze. The Affirmative's
network says that when Nebius defaults, a broad sell-off in shares and credit
came first in 33% of cases and public credit was shut in 18%. If 33% were the
true rate, nine clean cases out of nine would occur about 3% of the time. The
Affirmative used this fact only to set one row of PUB_CREDIT and did not check
what its network implies. My numbers give 22% and 11%.

**2. The anchor is reached only by assuming conditions the nine cases did not
have.** Two of the nine cases were severe with no prior credit stress. With no
prior de-risking and public credit open, the Affirmative's network gives severe
only 0.12. It reaches 0.22 by placing a prior broad sell-off in 24% of such
defaults. The cause is one row: peer funding stopped and capex doubt present,
without prior de-risking, has severe at 0.18. That is below the nine-case
average of 0.22, although the row describes the worst sector outcome and the
average includes the cases with no contagion at all.

**3. The fit to 5 / 2 / 2 is loose on two of three states.** 0.51 / 0.27 / 0.22
is five points low on contained and five high on credit stress. Mine is
0.55 / 0.23 / 0.22.

**4. Ordinary months are miscalibrated.** By the definition of the states an
ordinary month is 0.75 / 0.20 / 0.05. Without a Nebius default the
Affirmative's network gives 0.732 / 0.190 / 0.078, so severe months are over
half again as frequent as the definition allows. Mine gives
0.742 / 0.195 / 0.063, closer but still above 5% (see "Limits").

**5. Base rates are ignored in three places.**
- AI_DEMAND at 0.15 a month means a sector-wide shortfall would emerge in about
  86% of years, against facts showing rising spending guidance, customer
  prepayments and about $10 billion of new lending in four months.
- NBIS_DEF implies about 1% a month, or 11% a year, for a company with $7.4
  billion of cash against $112.5 million of quarterly interest. The
  Affirmative's own arithmetic says cash lasts about a quarter after a funding
  failure, which is longer than the horizon.
- CRWV_DEF at 0.10 with both adverse parents is a 72% annualised rate, although
  the Affirmative itself says a default needs time to materialise.

**6. One funding fact is misread.** The 75 to 85% of 2027 capital spending is to
come from customer prepayments and asset-backed financing together. The
Affirmative assigns all of it to lenders ("the asset-backed channel carries the
bulk of the plan"). Prepayments are customers' money, and PRIV_CREDIT is a
pull-back, not a closure, so 0.60 for private credit alone is too high. Public
credit alone at 0.35 is also too high: only the remaining 15 to 25% depends on
it, against $7.4 billion of cash and a $3.5 billion facility signed in October
2026.

**7. PRIV_CREDIT combinations carry unexplained reinforcement.** Combining the
Affirmative's own single-cause rows as independent causes gives 0.42, 0.55,
0.60 and 0.67. It wrote 0.65, 0.75, 0.75 and 0.90, which is 0.15 to 0.23 more,
while arguing that private funds react slowly.

**8. A Nebius default alone is given too much reach in AI_CAPEX_DOUBT.** The row
with demand on track and peers still funded is 0.30. The measured facts say a
Nebius event does not travel on its own: its share price is moved by the
semiconductor index, no link runs from it to broad indices, credit or Treasury
yields, and after the nine defaults the defaulter's sector moved -1.3 points on
average relative to the market.

## Node by node

| Node | Verdict | Affirmative | Mine |
|---|---|---|---|
| AI_DEMAND | Changed (flaw 5) | 0.15 | 0.10 |
| MKT_DERISK | One row changed (flaw 1) | yes 0.40, no 0.06 | yes 0.30, no 0.06 |
| PUB_CREDIT | One row changed (flaw 1) | yes 0.30, no 0.02 | yes 0.30, no 0.01 |
| PRIV_CREDIT | Baseline and single-cause rows kept; four combination rows lowered (flaw 7) | 0.65, 0.75, 0.75, 0.90 | 0.55, 0.65, 0.68, 0.82 |
| NBIS_REV | Kept | 0.70, 0.20 | 0.70, 0.20 |
| CRWV_DEF | Baseline kept; adverse rows lowered (flaw 5) | 0.10, 0.03, 0.03, 0.004 | 0.06, 0.02, 0.02, 0.004 |
| NBIS_FUND | Baseline, revenue-only and all-three rows kept; five rows lowered (flaw 6) | private only 0.60, public only 0.35, public+revenue 0.60, private+revenue 0.80, public+private 0.85 | 0.50, 0.25, 0.40, 0.75, 0.80 |
| NBIS_DEF | All rows halved, ratios kept (flaw 5) | 0.08, 0.004, 0.03, 0.001 | 0.04, 0.002, 0.015, 0.0005 |
| PEER_FUND | Kept in full | unchanged | unchanged |
| AI_CAPEX_DOUBT | Five rows kept; the three that turn on the Nebius default alone lowered (flaw 8) | 0.30, 0.70, 0.85 | 0.20, 0.65, 0.80 |
| MKT_REACTION | Four MKT_DERISK=yes rows kept; four MKT_DERISK=no rows changed (flaws 2 to 4) | see below | see below |

MKT_REACTION rows with MKT_DERISK=no, as [contained, credit stress, severe]:

| PEER_FUND | AI_CAPEX_DOUBT | Affirmative | Mine |
|---|---|---|---|
| yes | yes | 0.50, 0.32, 0.18 | 0.43, 0.24, 0.33 |
| yes | no | 0.66, 0.25, 0.09 | 0.68, 0.22, 0.10 |
| no | yes | 0.66, 0.25, 0.09 | 0.68, 0.22, 0.10 |
| no | no | 0.82, 0.15, 0.03 | 0.81, 0.17, 0.02 |

The full reasons, with the fact used for each node, are in `p2_negative.json`.

## What my numbers imply

| Quantity | Measured or defined | Affirmative | Mine |
|---|---|---|---|
| Reaction, default with public credit open | 0.56 / 0.22 / 0.22 (nine cases) | 0.51 / 0.27 / 0.22 | 0.55 / 0.23 / 0.22 |
| Same, and no prior broad de-risking | not measured separately | 0.63 / 0.26 / 0.12 | 0.62 / 0.21 / 0.17 |
| Reaction with no Nebius default | 0.75 / 0.20 / 0.05 (definition) | 0.73 / 0.19 / 0.08 | 0.74 / 0.19 / 0.06 |
| Broad de-risking before a default | rare in nine of nine | 0.33 | 0.22 |
| Public credit shut at a default | 0 of 9 | 0.18 | 0.11 |
| Nebius default, per month | not measured | 1.0% | 0.4% |
| Reaction given a default, all cases | not measured | 0.47 / 0.28 / 0.25 | 0.52 / 0.24 / 0.25 |

Given a default, my network attributes it to a funding failure in 0.81 of
cases, a revenue shortfall in 0.75, a private-credit pull-back in 0.38 and a
sector demand shortfall in 0.35. Peer funding stops in 0.59 and capex doubt
arises in 0.60.

## Limits of my own case

- The headline answer barely moves: given a default, severe is 0.25 in both
  versions. My changes shift weight from credit stress to contained and change
  where the severe cases come from (sector contagion, not a prior market-wide
  sell-off).
- The nine cases are few. Reading "public credit functioning in the three
  months before" as "no broad de-risking" is an approximation: a late sell-off
  inside the last month is possible. That is why I moved P(de-risking | default)
  to 0.22 and not lower.
- My network still makes ordinary months severe 6.3% of the time against the
  defined 5%. Closing the gap would need an all-benign row with severe near
  zero, which I do not find credible.
- Halving NBIS_DEF keeps every ratio, so it changes the unconditional default
  rate and nothing in the answer once a default is assumed.
- AI_DEMAND, MKT_DERISK, the levels of PRIV_CREDIT, CRWV_DEF and NBIS_DEF, and
  the split between MKT_REACTION rows remain judgement, as they are for the
  Affirmative.
