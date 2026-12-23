# Negative: critique of the Affirmative's probabilities

## Verdict in brief
I recomputed the Affirmative's implied figures by exact enumeration and they
are stated correctly. Most of its tables are sound and I keep them unchanged:
PUB_CREDIT, PRIV_CREDIT, CRWV_DEF, NBIS_FUND, NBIS_DEF and PEER_FUND (44 of the
55 rows in total are kept, counting the unchanged rows of the other tables).

I change 11 rows in five tables, for four reasons:

1. The nine-episode count is matched under the wrong condition (MKT_REACTION).
2. The tables put too many severe months into ordinary times (MKT_REACTION).
3. The tables imply a prior broad sell-off far more often than the nine
   episodes show (MKT_DERISK, AI_DEMAND).
4. Two numbers do not follow from the facts the Affirmative itself cites
   (AI_DEMAND, NBIS_REV), and one is too cautious (AI_CAPEX_DOUBT).

## Flaw 1: the measured count is reproduced only by mixing in sell-offs that did not happen
The inputs say how "public credit functioning" was measured in the nine past
defaults: the high-yield fund's move over the three months before the filing
was above its 25th percentile. That means none of the nine was preceded by a
broad credit sell-off. The count of 5 contained, 2 credit stress, 2 severe
therefore describes a default with **no prior sell-off**, not only one with
public credit open.

The Affirmative matched the count on "Nebius defaults, public credit open".
Under that condition its tables still carry a 16% chance of a prior broad
sell-off, and it is that share which lifts severe to 0.18. With no prior
sell-off its tables give:

| Nebius defaults, public credit open, no prior sell-off | contained | credit stress | severe |
|---|---|---|---|
| Measured (5, 2, 2 of 9) | 0.56 | 0.22 | 0.22 |
| Affirmative | 0.65 | 0.23 | 0.13 |
| Negative | 0.60 | 0.24 | 0.16 |

The Affirmative's severe figure is nearer one case in nine than the two
observed. I raise the severity of the three rows with no prior sell-off and at
least one of "peer funding stopped" or "AI spending doubted". I do not force an
exact match: the sample is nine, and the inputs say the averages cannot be told
apart from an ordinary month.

## Flaw 2: too many severe months when nothing is wrong
"Severe" is defined as the worst 5% of all months. The Affirmative reports
0.74 / 0.18 / 0.08 with no condition and calls it a match, but 7.6% severe is
half as much again as the definition allows, and credit stress (18%) is below
the 20% it should be.

The cause is the all-clear row (no prior sell-off, no stop in peer funding, no
doubt about AI spending), which the Affirmative sets at 0.04 severe. That row
applies in about eight months out of ten. Months with an adverse parent take a
large share of all bad months, so the all-clear row must sit well below 5%.
I set it to 0.80 / 0.18 / 0.02, and the sell-off-only row to 0.40 / 0.40 /
0.20 (a sell-off often continues, but rebounds are also common, so a 65%
chance of another bad month was too confident).

| No condition | contained | credit stress | severe |
|---|---|---|---|
| Definition | 0.75 | 0.20 | 0.05 |
| Affirmative | 0.74 | 0.18 | 0.08 |
| Negative | 0.74 | 0.20 | 0.05 |

Flaws 1 and 2 together: the Affirmative has severe mass in the wrong place,
too much in ordinary months and too little after a default that arrives in
calm markets.

## Flaw 3: a prior broad sell-off is implied too often
The Affirmative's tables imply that 23% of Nebius defaults follow a broad
sell-off. In the nine comparable defaults the number was 0. If 23% were right,
seeing 0 in 9 would have only about a 10% chance. Two changes bring this down
to 18% (0 in 9 then has a 17% chance): the lower AI_DEMAND prior below, and
MKT_DERISK given a demand shortfall trimmed from 0.35 to 0.30. I do not go
further, because AI is a much larger share of today's share market than the
sectors in the nine episodes were, and because Nebius does depend on open
markets for funding.

The same fact supports the Affirmative's PUB_CREDIT table: it implies public
credit is shut in about 11% of Nebius defaults, consistent with 0 in 9.

## Flaw 4: numbers that do not follow from the cited facts
- **AI_DEMAND prior, 0.10 to 0.05.** The node has no parents, so the number is
  the chance that a sector-wide shortfall appears during the month. A 10%
  chance every month compounds to 72% within a year. The facts cited point the
  other way: capital spending guidance rising from about $27bn to $40-45bn,
  customers prepaying, Microsoft and Meta named. 0.05 a month (46% a year) is
  still a cautious view. Judgement.
- **NBIS_REV given a demand shortfall, 0.60 to 0.75.** The Affirmative uses the
  low-end guidance to justify 0.15 when demand is intact (which I keep), then
  ignores it when demand falls short. A company already at the bottom of its
  range has no cushion, and its plan depends on selling new capacity, which
  existing contracts do not protect. Judgement, guided by that fact.
- **AI_CAPEX_DOUBT given a demand shortfall alone, 0.60 to 0.70.** A
  sector-wide shortfall of demand against expectations is itself the reason to
  doubt the spending plans; a 40% chance that investors do not come to doubt
  them is too generous. The two neighbouring two-cause rows move slightly to
  stay consistent (0.80 to 0.82, 0.82 to 0.85). Judgement.

## What I checked and kept
- **CRWV_DEF.** The inputs hold no CoreWeave figures, so I compared the table
  with what the tables imply for Nebius under the same two conditions (0.026,
  0.009, 0.014, 0.003). CoreWeave is equal or somewhat higher in every row.
  Fair; kept.
- **NBIS_FUND.** I considered giving the public market more weight, since
  convertible notes are most of the $14.2bn debt and more than half of the 2026
  raises. I kept the Affirmative's numbers: the forward plan leans on
  prepayments and asset-backed lenders, and one month of a closed window can be
  bridged by timing.
- **NBIS_DEF.** The cash, interest-cover and spending facts support a small
  chance of default inside a month even when funding fails. The tables imply
  about 0.35% a month overall, about 4% a year, plausible for an unrated,
  heavily indebted company. Kept.
- **PEER_FUND.** The sector fact (-1.3 points on average) would support a
  Nebius-alone number of 0.25 rather than 0.30. The difference is within
  judgement; kept.
- **PRIV_CREDIT, PUB_CREDIT.** Kept.

## Every changed row
| Node | Row | Affirmative | Negative |
|---|---|---|---|
| AI_DEMAND | prior | 0.10 | 0.05 |
| MKT_DERISK | AI_DEMAND=yes | 0.35 | 0.30 |
| NBIS_REV | AI_DEMAND=yes | 0.60 | 0.75 |
| AI_CAPEX_DOUBT | demand short, Nebius default, peer funding open | 0.80 | 0.82 |
| AI_CAPEX_DOUBT | demand short, no default, peer funding stopped | 0.82 | 0.85 |
| AI_CAPEX_DOUBT | demand short only | 0.60 | 0.70 |
| MKT_REACTION | prior sell-off only | 0.35 / 0.40 / 0.25 | 0.40 / 0.40 / 0.20 |
| MKT_REACTION | no sell-off, peer funding stopped, spending doubted | 0.42 / 0.32 / 0.26 | 0.30 / 0.30 / 0.40 |
| MKT_REACTION | no sell-off, peer funding stopped only | 0.64 / 0.24 / 0.12 | 0.57 / 0.27 / 0.16 |
| MKT_REACTION | no sell-off, spending doubted only | 0.62 / 0.25 / 0.13 | 0.57 / 0.27 / 0.16 |
| MKT_REACTION | all clear | 0.81 / 0.15 / 0.04 | 0.80 / 0.18 / 0.02 |

## What my tables imply (exact enumeration)
| Given | contained | credit stress | severe |
|---|---|---|---|
| Nothing | 0.74 | 0.20 | 0.05 |
| Nebius defaults | 0.53 | 0.26 | 0.21 |
| Nebius defaults, public credit open | 0.56 | 0.25 | 0.19 |
| Nebius defaults, public credit open, no prior sell-off | 0.60 | 0.24 | 0.16 |

Given a Nebius default my tables also imply: demand shortfall 0.21 (Affirmative
0.33), broad sell-off beforehand 0.18 (0.23), public credit shut 0.09 (0.11),
peer funding stops 0.40 (0.43), doubt about AI spending 0.47 (0.53), CoreWeave
default 0.015 (0.018). Default chance for the month: 0.35% (0.39%).

The headline answer barely moves (severe after a default 0.21 against 0.20).
What changes is where it comes from: less from a market that was already
falling, more from the default itself landing in calm markets, which is what
the nine episodes recorded.

## Consistency
- No 0 or 1 anywhere; every MKT_REACTION row sums to 1.
- In every table, adding an adverse parent state never lowers the adverse
  outcome; for MKT_REACTION it never raises "contained" or lowers "severe".
  Checked by program over every row.
- Graph, node names, parents and row keys are unchanged from the skeleton.

## Weak points of my own version
- The no-sell-off row with both sector causes present (severe 0.40) is steep.
  It is what the nine-episode count requires once the count is placed under
  the right condition, but it rests on nine episodes.
- My reading that "public credit functioning" also means "no prior broad
  sell-off" covers the credit half of MKT_DERISK only; the inputs give no
  matching measure for shares.
- The AI_DEMAND prior remains judgement. Halving it lowers the share of
  defaults traced to a demand shortfall from 0.33 to 0.21.
