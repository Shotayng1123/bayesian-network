# Results: single agent against debate

Written by `compare.py`. Rules in `protocol.md`.

## Each side

| Side | Links per run | All valid | In all three runs | In any run | Repeatability | Average distance between runs | Consensus links |
|---|---|---|---|---|---|---|---|
| Debate | 22 / 22 / 22 | yes | 17 | 27 | 63% | 6.7 | 22 |
| Single agent | 21 / 21 / 21 | yes | 19 | 23 | 83% | 2.7 | 21 |
| First speakers | 22 / 21 / 21 | yes | 19 | 24 | 79% | 3.3 | 21 |

## Single agent against debate: links

- Average distance across sides 8.56, within sides 4.67. Splits with a gap at least as large as the real one: 1 of 10. **Difference detected.**
- Consensus graphs share 17 links.
- Only in the debate consensus: CRWV_DEF -> PEER_FUND, CRWV_DEF -> PRIV_CREDIT, PEER_FUND -> AI_CAPEX_DOUBT, PEER_FUND -> MKT_REACTION, PUB_CREDIT -> CRWV_DEF
- Only in the other consensus: CRWV_DEF -> AI_CAPEX_DOUBT, CRWV_DEF -> MKT_REACTION, PEER_FUND -> CRWV_DEF, PUB_CREDIT -> PEER_FUND
- Drawn in opposite directions: CRWV_DEF -> PEER_FUND

## First speakers against debate: links

- Average distance across sides 5.33, within sides 5.00. Splits with a gap at least as large as the real one: 5 of 10. **No difference detected.**
- Consensus graphs share 21 links.
- Only in the debate consensus: AI_DEMAND -> PRIV_CREDIT
- Only in the other consensus: none
- Drawn in opposite directions: none

## Structure in words (consensus graphs)

| | Debate | Single agent | First speakers |
|---|---|---|---|
| Root causes | AI_DEMAND | AI_DEMAND | AI_DEMAND |
| Direct causes of the default | NBIS_FUND, NBIS_REV | NBIS_FUND, NBIS_REV | NBIS_FUND, NBIS_REV |
| Direct consequences of the default | AI_CAPEX_DOUBT, PEER_FUND | AI_CAPEX_DOUBT, PEER_FUND | AI_CAPEX_DOUBT, PEER_FUND |
| Direct causes of the market reaction | AI_CAPEX_DOUBT, MKT_DERISK, PEER_FUND | AI_CAPEX_DOUBT, CRWV_DEF, MKT_DERISK | AI_CAPEX_DOUBT, MKT_DERISK, PEER_FUND |

## Every link

| Link | Debate | Single agent | First speakers |
|---|---|---|---|
| AI_DEMAND -> MKT_DERISK | 3 of 3 | 3 of 3 | 3 of 3 |
| MKT_DERISK -> PUB_CREDIT | 3 of 3 | 3 of 3 | 3 of 3 |
| CRWV_DEF -> PUB_CREDIT | 0 of 3 | 0 of 3 | 1 of 3 |
| MKT_DERISK -> PRIV_CREDIT | 3 of 3 | 3 of 3 | 3 of 3 |
| AI_DEMAND -> PRIV_CREDIT | 3 of 3 | 3 of 3 | 0 of 3 |
| CRWV_DEF -> PRIV_CREDIT | 2 of 3 | 0 of 3 | 3 of 3 |
| AI_DEMAND -> NBIS_REV | 3 of 3 | 3 of 3 | 3 of 3 |
| MKT_DERISK -> CRWV_DEF | 1 of 3 | 0 of 3 | 1 of 3 |
| PUB_CREDIT -> CRWV_DEF | 2 of 3 | 1 of 3 | 2 of 3 |
| PRIV_CREDIT -> CRWV_DEF | 1 of 3 | 0 of 3 | 0 of 3 |
| AI_DEMAND -> CRWV_DEF | 3 of 3 | 3 of 3 | 3 of 3 |
| PEER_FUND -> CRWV_DEF | 0 of 3 | 3 of 3 | 0 of 3 |
| PUB_CREDIT -> NBIS_FUND | 3 of 3 | 3 of 3 | 3 of 3 |
| PRIV_CREDIT -> NBIS_FUND | 3 of 3 | 3 of 3 | 3 of 3 |
| NBIS_REV -> NBIS_FUND | 2 of 3 | 3 of 3 | 3 of 3 |
| CRWV_DEF -> NBIS_FUND | 1 of 3 | 0 of 3 | 0 of 3 |
| NBIS_REV -> NBIS_DEF | 3 of 3 | 3 of 3 | 3 of 3 |
| NBIS_FUND -> NBIS_DEF | 3 of 3 | 3 of 3 | 3 of 3 |
| PUB_CREDIT -> PEER_FUND | 0 of 3 | 2 of 3 | 1 of 3 |
| PRIV_CREDIT -> PEER_FUND | 3 of 3 | 3 of 3 | 3 of 3 |
| CRWV_DEF -> PEER_FUND | 2 of 3 | 0 of 3 | 2 of 3 |
| NBIS_DEF -> PEER_FUND | 3 of 3 | 3 of 3 | 3 of 3 |
| AI_CAPEX_DOUBT -> PEER_FUND | 1 of 3 | 1 of 3 | 0 of 3 |
| AI_DEMAND -> AI_CAPEX_DOUBT | 3 of 3 | 3 of 3 | 3 of 3 |
| CRWV_DEF -> AI_CAPEX_DOUBT | 1 of 3 | 2 of 3 | 0 of 3 |
| NBIS_DEF -> AI_CAPEX_DOUBT | 3 of 3 | 3 of 3 | 3 of 3 |
| PEER_FUND -> AI_CAPEX_DOUBT | 2 of 3 | 0 of 3 | 3 of 3 |
| MKT_DERISK -> MKT_REACTION | 3 of 3 | 3 of 3 | 3 of 3 |
| CRWV_DEF -> MKT_REACTION | 0 of 3 | 3 of 3 | 0 of 3 |
| PEER_FUND -> MKT_REACTION | 3 of 3 | 0 of 3 | 3 of 3 |
| AI_CAPEX_DOUBT -> MKT_REACTION | 3 of 3 | 3 of 3 | 3 of 3 |

## Effect on the answer

Chance of a severe market reaction, with the debate network's probabilities fitted to each graph.

| Scenario | Debate consensus | Single agent consensus | First speakers consensus | Single debate graphs, lowest to highest | Three probability debates, lowest to highest |
|---|---|---|---|---|---|
| Nebius defaults, cause left open | 19.8% | 14.8% (matters) | 18.8% | 19.7% to 20.5% | 20.5% to 24.5% |
| Market-wide funding freeze | 46.6% | 40.2% | 45.6% | 46.1% to 46.6% | 42.0% to 50.4% |
| Nebius-specific revenue shortfall | 11.5% | 8.1% (matters) | 11.8% | 11.4% to 12.1% | 10.4% to 13.4% |
| Private credit pulls back | 24.7% | 11.4% (matters) | 22.5% | 22.1% to 24.7% | 20.5% to 27.0% |
| CoreWeave defaults too | 34.9% | 31.5% (matters) | 34.6% | 32.8% to 38.5% | 36.7% to 37.9% |
| Sector-wide AI demand shortfall | 36.2% | 28.3% (matters) | 33.0% | 36.2% to 38.0% | 35.1% to 41.7% |
| No default (baseline) | 5.4% | 5.3% | 5.3% | 5.2% to 5.4% | 5.0% to 6.3% |

Expected S&P 500 move, %:

| Scenario | Debate consensus | Single agent consensus | First speakers consensus |
|---|---|---|---|
| Nebius defaults, cause left open | -1.13 | -0.65 | -1.03 |
| Market-wide funding freeze | -3.85 | -3.28 | -3.76 |
| Nebius-specific revenue shortfall | -0.29 | +0.04 | -0.33 |
| Private credit pulls back | -1.60 | -0.30 | -1.39 |
| CoreWeave defaults too | -2.61 | -2.28 | -2.59 |
| Sector-wide AI demand shortfall | -2.75 | -2.01 | -2.46 |
| No default (baseline) | +0.31 | +0.31 | +0.31 |

## What each debate changed

| Debate | Judge's graph equals | Links added to the first speaker's graph | Links removed |
|---|---|---|---|
| 1 | challenger's | AI_DEMAND -> PRIV_CREDIT, CRWV_DEF -> PEER_FUND | CRWV_DEF -> PUB_CREDIT, PUB_CREDIT -> PEER_FUND |
| 2 | challenger's | AI_CAPEX_DOUBT -> PEER_FUND, AI_DEMAND -> PRIV_CREDIT, CRWV_DEF -> AI_CAPEX_DOUBT | CRWV_DEF -> PEER_FUND, PEER_FUND -> AI_CAPEX_DOUBT |
| 3 | challenger's | AI_DEMAND -> PRIV_CREDIT, CRWV_DEF -> NBIS_FUND, PRIV_CREDIT -> CRWV_DEF | CRWV_DEF -> PRIV_CREDIT, NBIS_REV -> NBIS_FUND |
