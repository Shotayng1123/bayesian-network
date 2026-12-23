# Judge: choice per node

"A" is the Affirmative's table, "N" the Negative's. I propose no numbers of my
own. The figures both sides describe as "implied by the network" were
recomputed by exact enumeration and all of them reproduce.

- **MKT_DERISK: N.** The two tables differ only in the row for a sector demand
  shortfall (0.40 against 0.30). The Affirmative's network puts a broad
  sell-off before 33% of Nebius defaults, which sits badly with the measured
  fact that all nine comparable defaults came with credit functioning in the
  prior three months (nine clean cases out of nine would then occur about 3%
  of the time); the Negative's row is the better fit, and it concedes the
  mapping from that fact to this node is approximate.

- **PUB_CREDIT: N.** A close call: the only difference is 0.02 against 0.01
  for a shut market with no broad sell-off. The Negative's row is the more
  sensible base rate for a state that almost never occurs without a sell-off,
  but most of the fall it claims in "public credit shut at a default" (0.18 to
  0.11) comes from its other nodes; this row alone moves it only from 0.13 to
  0.11.

- **PRIV_CREDIT: N.** The baseline and the three single-cause rows are the
  same. The Affirmative says it combines causes "roughly as independent with
  some reinforcement", yet its four combination rows sit 0.15 to 0.23 above
  the independent combination of its own single rows (0.42, 0.55, 0.60, 0.67,
  which I confirmed) while it also argues private funds react slowly; the
  Negative's rows are more consistent with that stated rule and stay
  monotonic.

- **AI_DEMAND: N.** Neither prior is measured. The Negative's is the more
  sensible one-month base rate given rising spending guidance, customer
  prepayments and about $10 billion of new lending in four months, and it
  brings the network's ordinary month closer to the 5% severe share that the
  state definition requires (7.8% with the Affirmative's network, 6.9% after
  changing this prior alone).

- **NBIS_REV: A.** The two tables are identical (0.70, 0.20) and uncontested,
  so the choice makes no difference; I keep the original. The low-end guidance
  supports a real baseline chance of a shortfall, and contracted revenue from
  the named customers justifies stopping at 0.70.

- **CRWV_DEF: N.** The baseline is shared and rests on the fact that no
  comparable default was found in 2025 or 2026. The Affirmative's adverse rows
  contradict its own statement that a default needs time to materialise (0.10
  in one month is about 72% a year); the Negative's lower rows respect the
  one-month horizon and keep the same ordering.

- **NBIS_FUND: N.** The Negative reads the funding fact correctly: the 75 to
  85% of 2027 capital spending comes from customer prepayments and
  asset-backed financing together, not from lenders alone as the Affirmative's
  reason assumes. Its rows follow from that reading, keep private credit above
  public credit, and explain the extra weight in the combination rows by the
  channels being substitutes for each other.

- **NBIS_DEF: N.** The ratios between rows are the same in both tables, so
  only the level is at issue. The Affirmative's own arithmetic says cash
  outlasts the one-month horizon even after a funding failure with spending
  uncut, which fits the Negative's lower levels better, as do $7.4 billion of
  cash against $112.5 million of quarterly interest and the absence of any
  comparable default in 2025 or 2026.

- **PEER_FUND: A.** The two tables are identical and the Negative endorses
  every row, so the choice makes no difference; I keep the original. The
  Nebius-default-only row is properly held between the two measured facts (a
  sector move of only -1.3 points on average after past defaults, and
  Nebius's share price moving with CoreWeave's).

- **AI_CAPEX_DOUBT: N.** A close call on three rows, with the same facts cited
  by both sides. The contested row already assumes demand is on track and
  peers are still funded, that is, that the default was received as a
  one-company event, and the measured facts (no link from Nebius's share price
  to broad markets, and a sector move after past defaults that cannot be told
  apart from an ordinary month) favour the lower figure there; the effect on
  the final answer is small.

- **MKT_REACTION: N.** The four rows with prior de-risking are shared. In the
  Affirmative's table the worst sector outcome without prior de-risking has
  severe at 0.18, below the nine-case average of 0.22, although those nine
  cases had no prior credit stress and include cases with no contagion at
  all; its fit to 5 / 2 / 2 therefore depends on assuming a prior sell-off the
  nine cases did not have. The Negative's rows remove that inconsistency,
  reproduce the measured frequency more closely (0.55 / 0.23 / 0.22 against
  0.51 / 0.27 / 0.22) and remain monotonic, though both fits rest on only nine
  cases.

Note: because NBIS_REV and PEER_FUND are identical in the two sets, the
network selected here is numerically the Negative's network.
