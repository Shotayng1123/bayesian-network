# Judge: choice and reason for each node

The choices are in `p3_judge.json`. I propose no numbers of my own. Seven
nodes have identical tables in both versions; for those I record "A",
because the table is the Affirmative's and the Negative adopted it unchanged,
so the choice changes nothing. Four nodes differ, and on all four I choose
the Negative. I recomputed the whole network for both versions and the
figures each side states for its own table are correct.

| Check (recomputed) | Measured | Affirmative | Negative |
|---|---|---|---|
| All months: contained / credit stress / severe | 0.75 / 0.20 / 0.05 | 0.739 / 0.198 / 0.062 | 0.749 / 0.200 / 0.051 |
| Nebius default, public credit open | 0.56 / 0.22 / 0.22 | 0.52 / 0.26 / 0.22 | 0.56 / 0.25 / 0.20 |
| Nebius default in a month | none | 0.45% | 0.24% |

Because I take the Negative's version of all four changed nodes, the chosen
set is the Negative's whole table and its checks above apply to it exactly.

## Nodes where the two versions differ

**AI_DEMAND: N (0.05 against 0.07).** The Affirmative lifts the prior on
Nebius's low-end revenue guidance, yet in NBIS_REV it explains the same
shortfall by late capacity delivery and not by customers, so one company fact
is used as sector evidence in one table and denied that meaning in another.
Neither number is measured; the Negative's is the one free of that
inconsistency and sits closer to a sensible one-month rate, although 5% a
month (46% a year) is still high and remains pure judgement.

**NBIS_DEF: N.** The Affirmative justifies 2.5% and 5% by cash running out
"within a quarter", but the measured facts give about $2.4 billion of capital
spending a month against $7.4 billion of cash, so cash cannot run out inside
the one-month horizon and the reason does not support the level. The
Negative's row for a revenue miss with funding available (0.001) also agrees
with the Affirmative's own statement that such a miss "barely matters within
a month", where the Affirmative's 0.003 is six times its baseline. The
direction is established by the facts; the exact levels (0.012, 0.03) are
judgement.

**PEER_FUND: N, a close call.** Only the three rows with private credit
still lending and at least one default differ, by ten points each. The
Negative's "counted twice" is overstated: a table conditional on its parents
does not double count, and lenders can drop one sector while lending
elsewhere. Its underlying point holds, though: these rows are conditional on
the sector's main lenders not having pulled back, and the measured fact both
sides cite (defaulter's sector -1.3 points on average against the S&P 500,
range -20 to +10, reaction contained in 5 of 9) describes a default that
usually does not turn funding against the sector, which the lower numbers
fit slightly better. The network-level checks do not separate the two
versions on this node.

**MKT_REACTION: N.** Two reasons. First, agreement with the state
definitions: the Affirmative's table returns severe in 6.2% of all months,
above the 5% the definition allows; the Negative's returns 5.1%, and both
fit the nine past defaults to within one case. Second, logic: the inputs
place the sell-off before the default and the reaction in the 21 trading
days after it, so the Affirmative's "almost by definition a bad month" does
not follow, and its four-in-five persistence has no measured support.
Weaknesses of the Negative's table, which I note but do not find decisive:
its sell-off rows are equally unmeasured, its 5.1% is still marginally above
5%, and the move of severe from 0.23 to 0.26 in the row "peers cut off and
doubt, no sell-off" is an admitted fitting adjustment with no evidence of
its own.

## Nodes where the two versions are identical (recorded as A)

**MKT_DERISK: A.** Identical tables (0.40 / 0.08). The 0.08 is anchored on
the percentile definitions and the 0.40 is judgement, kept below one half by
the measured absence of a link from Nebius's shares to broad markets.

**PUB_CREDIT: A.** Identical tables (0.25 / 0.01). The low row agrees with
public credit functioning before all nine comparable defaults; the
Negative's caveat that this fact defines "functioning" loosely, so it
supports the row without fixing its level, is correct.

**PRIV_CREDIT: A.** Identical tables. No measured fact gives a frequency;
the rows rise with every added adverse parent and the 0.03 baseline agrees
with the 2026 asset-backed and secured facilities in the inputs.

**NBIS_REV: A.** Identical tables (0.65 / 0.20). The 0.20 follows the
low-end guidance in the inputs; the levels are judgement and both sides say
so.

**CRWV_DEF: A.** Identical tables. The inputs hold no CoreWeave figures, so
all four rows are judgement; the monthly base rate of 0.3% is sensible for
the horizon and agrees with no comparable default being found in 2025 or
2026.

**NBIS_FUND: A.** Identical tables. The heavier weight on private credit
follows the measured 75 to 85% share of prepayments and asset-backed
financing, and the Negative's check of the 2% baseline against the monthly
funding pace the plan needs supports it.

**AI_CAPEX_DOUBT: A.** Identical tables. Judgement, braked by the measured
sector fact, with every added adverse parent raising the number and no 0 or
1.

## Checks that apply to both versions

No table in either version contains a 0 or a 1, every MKT_REACTION row sums
to 1, and in every table turning one parent adverse raises the adverse
outcome (in MKT_REACTION it lowers contained and raises severe).
