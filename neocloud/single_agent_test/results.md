# Results: single agent against debate

Written by `compare.py`. Rules in `protocol.md`. The main comparison is the first row of the second table: both sides run on 31 December in the same setup.

## Each side

| Side | Links per run | All valid | In all three runs | In any run | Repeatability | Average distance between runs | Consensus links | CoreWeave default relative to Nebius default, per run |
|---|---|---|---|---|---|---|---|---|
| Debate, 31 Dec | 19 / 19 / 22 | yes | 14 | 27 | 52% | 8.7 | 19 | after, after, before |
| Single agent, 31 Dec | 21 / 21 / 21 | yes | 19 | 23 | 83% | 2.7 | 21 | after, after, after |
| First speakers, 31 Dec | 20 / 20 / 21 | yes | 16 | 25 | 64% | 6.0 | 20 | after, after, no path |
| Debate, 23 Dec | 22 / 22 / 22 | yes | 17 | 27 | 63% | 6.7 | 22 | before, before, before |
| First speakers, 23 Dec | 22 / 21 / 21 | yes | 19 | 24 | 79% | 3.3 | 21 | before, before, before |

## Links: side against side

| Comparison | Distance across | Distance within | Splits with a gap as large | Verdict by the rule | Links shared by the consensus graphs | Only in the first | Only in the second |
|---|---|---|---|---|---|---|---|
| Debate, 31 Dec vs Single agent, 31 Dec | 9.44 | 5.67 | 1 of 10 | difference detected | 15 | AI_CAPEX_DOUBT -> MKT_DERISK, AI_CAPEX_DOUBT -> PEER_FUND, PEER_FUND -> MKT_REACTION, PUB_CREDIT -> CRWV_DEF | AI_CAPEX_DOUBT -> MKT_REACTION, AI_DEMAND -> MKT_DERISK, AI_DEMAND -> PRIV_CREDIT, CRWV_DEF -> AI_CAPEX_DOUBT, NBIS_DEF -> AI_CAPEX_DOUBT, PUB_CREDIT -> PEER_FUND |
| Debate, 23 Dec vs Single agent, 31 Dec | 8.56 | 4.67 | 1 of 10 | difference detected | 17 | CRWV_DEF -> PEER_FUND, CRWV_DEF -> PRIV_CREDIT, PEER_FUND -> AI_CAPEX_DOUBT, PEER_FUND -> MKT_REACTION, PUB_CREDIT -> CRWV_DEF | CRWV_DEF -> AI_CAPEX_DOUBT, CRWV_DEF -> MKT_REACTION, PEER_FUND -> CRWV_DEF, PUB_CREDIT -> PEER_FUND |
| Debate, 23 Dec vs Debate, 31 Dec | 11.11 | 7.67 | 1 of 10 | difference detected | 15 | AI_CAPEX_DOUBT -> MKT_REACTION, AI_DEMAND -> MKT_DERISK, AI_DEMAND -> PRIV_CREDIT, CRWV_DEF -> PEER_FUND, CRWV_DEF -> PRIV_CREDIT, NBIS_DEF -> AI_CAPEX_DOUBT, PEER_FUND -> AI_CAPEX_DOUBT | AI_CAPEX_DOUBT -> MKT_DERISK, AI_CAPEX_DOUBT -> PEER_FUND, CRWV_DEF -> MKT_REACTION, PEER_FUND -> CRWV_DEF |
| First speakers, 23 Dec vs First speakers, 31 Dec | 6.78 | 4.67 | 2 of 10 | no difference detected | 17 | CRWV_DEF -> PEER_FUND, CRWV_DEF -> PRIV_CREDIT, PEER_FUND -> MKT_REACTION, PUB_CREDIT -> CRWV_DEF | CRWV_DEF -> MKT_REACTION, PEER_FUND -> CRWV_DEF, PUB_CREDIT -> PEER_FUND |
| First speakers, 31 Dec vs Single agent, 31 Dec | 4.89 | 4.33 | 6 of 10 | no difference detected | 19 | PEER_FUND -> AI_CAPEX_DOUBT | AI_DEMAND -> PRIV_CREDIT, CRWV_DEF -> AI_CAPEX_DOUBT |
| First speakers, 31 Dec vs Debate, 31 Dec | 9.00 | 7.33 | 6 of 10 | no difference detected | 15 | AI_CAPEX_DOUBT -> MKT_REACTION, AI_DEMAND -> MKT_DERISK, NBIS_DEF -> AI_CAPEX_DOUBT, PEER_FUND -> AI_CAPEX_DOUBT, PUB_CREDIT -> PEER_FUND | AI_CAPEX_DOUBT -> MKT_DERISK, AI_CAPEX_DOUBT -> PEER_FUND, PEER_FUND -> MKT_REACTION, PUB_CREDIT -> CRWV_DEF |

First speakers are not independent of the debate they opened.

## Structure in words (consensus graphs)

| | Debate, 31 Dec | Single agent, 31 Dec | First speakers, 31 Dec | Debate, 23 Dec | First speakers, 23 Dec |
|---|---|---|---|---|---|
| Root causes | AI_DEMAND | AI_DEMAND | AI_DEMAND | AI_DEMAND | AI_DEMAND |
| Direct causes of the default | NBIS_FUND, NBIS_REV | NBIS_FUND, NBIS_REV | NBIS_FUND, NBIS_REV | NBIS_FUND, NBIS_REV | NBIS_FUND, NBIS_REV |
| Direct consequences of the default | PEER_FUND | AI_CAPEX_DOUBT, PEER_FUND | AI_CAPEX_DOUBT, PEER_FUND | AI_CAPEX_DOUBT, PEER_FUND | AI_CAPEX_DOUBT, PEER_FUND |
| Direct causes of the market reaction | CRWV_DEF, MKT_DERISK, PEER_FUND | AI_CAPEX_DOUBT, CRWV_DEF, MKT_DERISK | AI_CAPEX_DOUBT, CRWV_DEF, MKT_DERISK | AI_CAPEX_DOUBT, MKT_DERISK, PEER_FUND | AI_CAPEX_DOUBT, MKT_DERISK, PEER_FUND |

## Every link: runs out of 3

| Link | Debate, 31 Dec | Single agent, 31 Dec | First speakers, 31 Dec | Debate, 23 Dec | First speakers, 23 Dec |
|---|---|---|---|---|---|
| AI_DEMAND -> MKT_DERISK | 1 | 3 | 3 | 3 | 3 |
| AI_CAPEX_DOUBT -> MKT_DERISK | 2 | 0 | 0 | 0 | 0 |
| MKT_DERISK -> PUB_CREDIT | 3 | 3 | 3 | 3 | 3 |
| CRWV_DEF -> PUB_CREDIT | 0 | 0 | 0 | 0 | 1 |
| MKT_DERISK -> PRIV_CREDIT | 3 | 3 | 3 | 3 | 3 |
| AI_DEMAND -> PRIV_CREDIT | 0 | 3 | 0 | 3 | 0 |
| CRWV_DEF -> PRIV_CREDIT | 0 | 0 | 0 | 2 | 3 |
| AI_CAPEX_DOUBT -> PRIV_CREDIT | 1 | 0 | 0 | 0 | 0 |
| AI_DEMAND -> NBIS_REV | 3 | 3 | 3 | 3 | 3 |
| MKT_DERISK -> CRWV_DEF | 0 | 0 | 0 | 1 | 1 |
| PUB_CREDIT -> CRWV_DEF | 2 | 1 | 1 | 2 | 2 |
| PRIV_CREDIT -> CRWV_DEF | 1 | 0 | 1 | 1 | 0 |
| AI_DEMAND -> CRWV_DEF | 3 | 3 | 3 | 3 | 3 |
| PEER_FUND -> CRWV_DEF | 2 | 3 | 2 | 0 | 0 |
| PUB_CREDIT -> NBIS_FUND | 3 | 3 | 3 | 3 | 3 |
| PRIV_CREDIT -> NBIS_FUND | 3 | 3 | 3 | 3 | 3 |
| NBIS_REV -> NBIS_FUND | 2 | 3 | 3 | 2 | 3 |
| CRWV_DEF -> NBIS_FUND | 0 | 0 | 0 | 1 | 0 |
| AI_CAPEX_DOUBT -> NBIS_FUND | 1 | 0 | 0 | 0 | 0 |
| NBIS_REV -> NBIS_DEF | 3 | 3 | 3 | 3 | 3 |
| CRWV_DEF -> NBIS_DEF | 1 | 0 | 0 | 0 | 0 |
| NBIS_FUND -> NBIS_DEF | 3 | 3 | 3 | 3 | 3 |
| PUB_CREDIT -> PEER_FUND | 0 | 2 | 2 | 0 | 1 |
| PRIV_CREDIT -> PEER_FUND | 3 | 3 | 3 | 3 | 3 |
| CRWV_DEF -> PEER_FUND | 0 | 0 | 0 | 2 | 2 |
| NBIS_DEF -> PEER_FUND | 3 | 3 | 3 | 3 | 3 |
| AI_CAPEX_DOUBT -> PEER_FUND | 3 | 1 | 1 | 1 | 0 |
| AI_DEMAND -> AI_CAPEX_DOUBT | 3 | 3 | 3 | 3 | 3 |
| CRWV_DEF -> AI_CAPEX_DOUBT | 1 | 2 | 1 | 1 | 0 |
| NBIS_DEF -> AI_CAPEX_DOUBT | 1 | 3 | 3 | 3 | 3 |
| PEER_FUND -> AI_CAPEX_DOUBT | 0 | 0 | 2 | 2 | 3 |
| MKT_DERISK -> MKT_REACTION | 3 | 3 | 3 | 3 | 3 |
| CRWV_DEF -> MKT_REACTION | 2 | 3 | 2 | 0 | 0 |
| PEER_FUND -> MKT_REACTION | 3 | 0 | 1 | 3 | 3 |
| AI_CAPEX_DOUBT -> MKT_REACTION | 1 | 3 | 3 | 3 | 3 |

## Effect of the links on the answer

Chance of a severe market reaction, with the 23 December network's probabilities fitted to each graph. 'Matters' compares the single agent with the same-day debate, by the rule in the protocol.

| Scenario | Debate, 31 Dec: consensus (runs) | Single agent, 31 Dec: consensus (runs) | Debate, 23 Dec: consensus (runs) | Three probability debates | Spread | Single against same-day debate |
|---|---|---|---|---|---|---|
| Nebius defaults, cause left open | 14.3% (14.7% to 18.5%) | 14.8% (14.7% to 14.8%) | 19.8% (19.7% to 20.5%) | 20.5% to 24.5% | 4.0 pts | +0.5 pts, does not matter |
| Market-wide funding freeze | 40.8% (41.0% to 44.8%) | 40.2% (40.2% to 40.7%) | 46.6% (46.1% to 46.6%) | 42.0% to 50.4% | 8.4 pts | -0.6 pts, does not matter |
| Nebius-specific revenue shortfall | 8.0% (7.9% to 11.6%) | 8.1% (8.0% to 8.1%) | 11.5% (11.4% to 12.1%) | 10.4% to 13.4% | 2.9 pts | +0.1 pts, does not matter |
| Private credit pulls back | 18.2% (18.3% to 19.5%) | 11.4% (11.2% to 11.4%) | 24.7% (22.1% to 24.7%) | 20.5% to 27.0% | 6.5 pts | -6.8 pts, matters |
| CoreWeave defaults too | 33.0% (30.2% to 34.4%) | 31.5% (31.5% to 33.3%) | 34.9% (32.8% to 38.5%) | 36.7% to 37.9% | 1.2 pts | -1.5 pts, matters |
| Sector-wide AI demand shortfall | 20.3% (22.4% to 35.6%) | 28.3% (28.3% to 28.3%) | 36.2% (36.2% to 38.0%) | 35.1% to 41.7% | 6.6 pts | +8.0 pts, matters |
| No default (baseline) | 5.3% (5.2% to 5.4%) | 5.3% (5.3% to 5.3%) | 5.4% (5.2% to 5.4%) | 5.0% to 6.3% | 1.3 pts | +0.1 pts, does not matter |

Expected S&P 500 move, %:

| Scenario | Debate, 31 Dec | Single agent, 31 Dec | Debate, 23 Dec |
|---|---|---|---|
| Nebius defaults, cause left open | -0.58 | -0.65 | -1.13 |
| Market-wide funding freeze | -3.32 | -3.28 | -3.85 |
| Nebius-specific revenue shortfall | +0.06 | +0.04 | -0.29 |
| Private credit pulls back | -0.97 | -0.30 | -1.60 |
| CoreWeave defaults too | -2.43 | -2.28 | -2.61 |
| Sector-wide AI demand shortfall | -1.18 | -2.01 | -2.75 |
| No default (baseline) | +0.32 | +0.31 | +0.31 |

## What each debate changed

| Debate | Judge's graph equals | Links added to the first speaker's graph | Links removed |
|---|---|---|---|
| Debate, 31 Dec, 1 | challenger's | AI_CAPEX_DOUBT -> MKT_DERISK, AI_CAPEX_DOUBT -> PEER_FUND, AI_CAPEX_DOUBT -> PRIV_CREDIT, PEER_FUND -> MKT_REACTION | AI_CAPEX_DOUBT -> MKT_REACTION, AI_DEMAND -> MKT_DERISK, NBIS_DEF -> AI_CAPEX_DOUBT, PEER_FUND -> AI_CAPEX_DOUBT, PUB_CREDIT -> PEER_FUND |
| Debate, 31 Dec, 2 | challenger's | AI_CAPEX_DOUBT -> MKT_DERISK, AI_CAPEX_DOUBT -> NBIS_FUND, AI_CAPEX_DOUBT -> PEER_FUND, PEER_FUND -> MKT_REACTION, PUB_CREDIT -> CRWV_DEF | AI_CAPEX_DOUBT -> MKT_REACTION, AI_DEMAND -> MKT_DERISK, NBIS_DEF -> AI_CAPEX_DOUBT, NBIS_REV -> NBIS_FUND, PEER_FUND -> AI_CAPEX_DOUBT, PUB_CREDIT -> PEER_FUND |
| Debate, 31 Dec, 3 | challenger's | CRWV_DEF -> NBIS_DEF | none |
| Debate, 23 Dec, 1 | challenger's | AI_DEMAND -> PRIV_CREDIT, CRWV_DEF -> PEER_FUND | CRWV_DEF -> PUB_CREDIT, PUB_CREDIT -> PEER_FUND |
| Debate, 23 Dec, 2 | challenger's | AI_CAPEX_DOUBT -> PEER_FUND, AI_DEMAND -> PRIV_CREDIT, CRWV_DEF -> AI_CAPEX_DOUBT | CRWV_DEF -> PEER_FUND, PEER_FUND -> AI_CAPEX_DOUBT |
| Debate, 23 Dec, 3 | challenger's | AI_DEMAND -> PRIV_CREDIT, CRWV_DEF -> NBIS_FUND, PRIV_CREDIT -> CRWV_DEF | CRWV_DEF -> PRIV_CREDIT, NBIS_REV -> NBIS_FUND |
