# Judge: choice per node

I propose no numbers of my own. For each node I chose the whole table of the
Affirmative ("A") or of the Negative ("N"). I recomputed both sides' implied
figures by exact enumeration over the fixed graph; both sides report their own
figures correctly.

Six tables are identical in the two sets (PUB_CREDIT, PRIV_CREDIT, CRWV_DEF,
NBIS_FUND, NBIS_DEF, PEER_FUND). For these the choice changes nothing; I mark
them "A" because the Affirmative wrote them and the Negative adopted them
unchanged. The five tables that differ all go to the Negative, so the chosen
set as a whole equals the Negative's set, and the Negative's reported
implications apply to it as they stand.

| Node | Choice | Tables differ? |
|---|---|---|
| MKT_DERISK | N | yes |
| PUB_CREDIT | A | no |
| PRIV_CREDIT | A | no |
| AI_DEMAND | N | yes |
| NBIS_REV | N | yes |
| CRWV_DEF | A | no |
| NBIS_FUND | A | no |
| NBIS_DEF | A | no |
| PEER_FUND | A | no |
| AI_CAPEX_DOUBT | N | yes |
| MKT_REACTION | N | yes |

## Reasons

**MKT_DERISK: N.** The only difference is the row for a demand shortfall, 0.35
against 0.30. The Negative ties its number to a measured fact: none of the nine
past defaults followed a bad credit quarter, while the Affirmative's tables
imply a prior broad sell-off in 23% of Nebius defaults (I confirm 0.225), which
would produce 0 in 9 only about one time in ten. This is the closest call of
the five: the fact covers credit over three months, not shares over one, as the
Negative itself admits.

**PUB_CREDIT: A.** Identical tables. The 0.01 baseline agrees with the fact that
public credit was functioning before all nine past defaults, and 0.25 in a
broad sell-off is a reasonable one-month figure; no 0 or 1.

**PRIV_CREDIT: A.** Identical tables. No measured fact covers this node; the
rows are built as independent causes and every added adverse parent raises the
number, so the table is consistent across rows.

**AI_DEMAND: N.** 0.05 is the more sensible one-month base rate. A 0.10 chance
each month compounds to about 72% within a year, which the cited facts (capital
spending guidance rising from $27bn to $40-45bn, customer prepayments, Microsoft
and Meta as customers) do not support; the Affirmative gives no fact for 0.10.

**NBIS_REV: N.** The Affirmative uses the low-end revenue guidance to justify
0.15 with demand intact but does not carry the same fact into the
demand-shortfall row. A company already at the bottom of its range has no
cushion against a sector-wide shortfall, so 0.75 is more consistent with the
fact than 0.60; existing contracts protect current revenue, not the planned
growth.

**CRWV_DEF: A.** Identical tables. The inputs hold no CoreWeave figures, the
0.003 baseline fits the fact that no comparable default was found for 2025 or
2026, and the rows rise with each adverse parent.

**NBIS_FUND: A.** Identical tables. The weights (private credit 0.45, public
credit 0.20, revenue 0.15) follow the stated funding plan of prepayments and
asset-backed financing for 75 to 85% of 2027 spending, and the rows are
monotone with no 0 or 1.

**NBIS_DEF: A.** Identical tables. Cash of $7.4bn and interest covered about
four times by adjusted EBITDA support a small chance of default inside one
month even when funding fails; the implied overall rate of about 0.35 to 0.39%
a month is a sensible base rate for an unrated, heavily indebted company.

**PEER_FUND: A.** Identical tables. The numbers balance the two measured facts
that pull in opposite directions (Nebius moves with CoreWeave; past defaulters'
sectors moved only -1.3 points on average), and combinations rise consistently.

**AI_CAPEX_DOUBT: N.** A sector-wide shortfall of demand against expectations is
close to the definition of a reason to doubt planned spending, so 0.70 for that
cause alone is more plausible than 0.60. The Negative's two-cause rows (0.82,
0.85) also sit closer to an independent combination of its single-cause rows
than the Affirmative's jump from 0.60 to 0.80.

**MKT_REACTION: N.** Two checks decide it, and I confirmed both by enumeration.
First, "severe" is by definition the worst 5% of months and "credit stress" the
next 20%: with no condition the Negative's tables give 0.74 / 0.20 / 0.05 and
the Affirmative's 0.74 / 0.18 / 0.08, so the Affirmative puts half as much
again into severe as the definition allows. Second, the nine past defaults all
came without a prior bad credit quarter; under that condition the Negative
gives 0.60 / 0.24 / 0.16 and the Affirmative 0.65 / 0.23 / 0.13 against the
measured 0.56 / 0.22 / 0.22, so the Negative is nearer on all three states.
One reservation: the Negative's row for no prior sell-off with both peer
funding stopped and spending doubted (severe 0.40) is steep and rests on nine
episodes, but it is explained, keeps the ordering across rows, and every row
sums to 1 with no 0 or 1.
