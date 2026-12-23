# Affirmative Debater: approach

The numbers are in `p1_affirmative.json`. Every node carries its own reason
there; this note explains how the table was built as a whole.

## What each number means

Every number is a probability for about one month. For a cause (the nodes
before the default) it is the chance that the condition arises in that
month; for a consequence it is the chance that it arises in the 21 trading
days after. Monthly probabilities of rare events are therefore small: a
company that defaults with 3.5% probability a year defaults with about 0.3%
probability in a month.

## Where measured facts set the number

| Node | Fact from the inputs file | How it is used |
|---|---|---|
| MKT_REACTION | Nine comparable defaults, all with public credit functioning: contained 5, credit stress 2, severe 2 | The network, given a Nebius default and public credit functioning, returns 0.52 / 0.26 / 0.22 against 0.56 / 0.22 / 0.22 measured |
| MKT_REACTION | The states are defined by percentiles: 75% / 20% / 5% of all months | The network returns 0.74 / 0.20 / 0.06 for an ordinary month |
| MKT_REACTION | S&P 500 -1.3% on average after those defaults, not distinguishable from an ordinary month | Without a prior sell-off, contained stays the most likely state in every row |
| PUB_CREDIT | Public credit was functioning before all 9 defaults; Nebius sold $5.75bn of convertible notes in August 2026 | A shut market is 1% without a sell-off |
| NBIS_REV | 2026 revenue guided to the low end of $3.0 to 3.4bn | 20% chance of a miss even with sector demand intact |
| NBIS_FUND | Prepayments and asset-backed financing are to cover 75 to 85% of 2027 capital spending of $40 to 45bn | Private credit weighs twice as much as public credit |
| NBIS_DEF | Cash $7.4bn, interest $112.5m a quarter, capital spending $7.3bn a quarter, debt mostly convertible notes | Default in a month is remote (0.05%) unless funding fails (2.5 to 5%) |
| CRWV_DEF | No default of a comparable GPU-cloud company found in 2025 or 2026 | Base rate 0.3% a month |
| PEER_FUND, AI_CAPEX_DOUBT | The defaulter's sector moved -1.3 points on average against the S&P 500, range -20 to +10; Nebius's shares move with CoreWeave's | A Nebius default alone cuts off peers in 40% and creates capital-spending doubt in 35%, not a majority |

## The key point about the nine past defaults

The 5 / 2 / 2 count is not the value of any single row of MKT_REACTION. The
nine cases are a mixture: in some a sell-off was already under way, in some
the sector lost funding, in some neither. So I did not copy 5 / 2 / 2 into a
row. I set the rows, then computed what the whole network returns when
Nebius has defaulted and public credit is functioning, and adjusted until
that matched the count to within one case out of nine. The same computation
checks that an ordinary month comes out at the 75 / 20 / 5 split the state
definitions require.

## Where the numbers are judgement

No measured fact gives a frequency for a sector-wide demand shortfall
(AI_DEMAND, 7%), a broad sell-off (MKT_DERISK, 8% rising to 40%), a
private-credit pullback (PRIV_CREDIT) or the level of CoreWeave's default
risk; the inputs hold no CoreWeave figures at all. These are judgement and
are marked as such in each reason. They are the weakest part of the table
and the natural place for the Negative Debater to press.

## What the table implies

- A Nebius default in a given month: 0.45% (about 5% a year).
- Given a default, the likely path is failed funding (80%) with a revenue
  miss (67%); a sector demand shortfall is present in 27% and a broad
  sell-off in 28%.
- Given a default, market reaction: contained 47%, credit stress 28%,
  severe 25%. This is a little worse than the nine past cases because the
  network also allows a default during a shut public market (13%), which
  none of the nine cases had.

## Direction checks

In every table each added adverse parent raises the adverse outcome. In
MKT_REACTION each added adverse parent lowers the contained share and
raises the severe share. No 0 or 1 is used.
