# Structure runs and consensus

| Run | Proposed / after challenge | Judge picked | Final links | Valid | Problems |
|---|---|---|---|---|---|
| 1 | 22 / 22 | negative | 22 | yes | none |
| 2 | 21 / 23 | neither exactly | 22 | yes | none |
| 3 | 21 / 22 | negative | 22 | yes | none |

A link needs 2 of 3 valid runs.

| Link | Runs that have it | In the consensus |
|---|---|---|
| AI_CAPEX_DOUBT -> MKT_REACTION | 1, 2, 3 (3) | yes |
| AI_DEMAND -> AI_CAPEX_DOUBT | 1, 2, 3 (3) | yes |
| AI_DEMAND -> CRWV_DEF | 1, 2, 3 (3) | yes |
| AI_DEMAND -> MKT_DERISK | 1, 2, 3 (3) | yes |
| AI_DEMAND -> NBIS_REV | 1, 2, 3 (3) | yes |
| AI_DEMAND -> PRIV_CREDIT | 1, 2, 3 (3) | yes |
| MKT_DERISK -> MKT_REACTION | 1, 2, 3 (3) | yes |
| MKT_DERISK -> PRIV_CREDIT | 1, 2, 3 (3) | yes |
| MKT_DERISK -> PUB_CREDIT | 1, 2, 3 (3) | yes |
| NBIS_DEF -> AI_CAPEX_DOUBT | 1, 2, 3 (3) | yes |
| NBIS_DEF -> PEER_FUND | 1, 2, 3 (3) | yes |
| NBIS_FUND -> NBIS_DEF | 1, 2, 3 (3) | yes |
| NBIS_REV -> NBIS_DEF | 1, 2, 3 (3) | yes |
| PEER_FUND -> MKT_REACTION | 1, 2, 3 (3) | yes |
| PRIV_CREDIT -> NBIS_FUND | 1, 2, 3 (3) | yes |
| PRIV_CREDIT -> PEER_FUND | 1, 2, 3 (3) | yes |
| PUB_CREDIT -> NBIS_FUND | 1, 2, 3 (3) | yes |
| CRWV_DEF -> PEER_FUND | 1, 3 (2) | yes |
| CRWV_DEF -> PRIV_CREDIT | 1, 2 (2) | yes |
| NBIS_REV -> NBIS_FUND | 1, 2 (2) | yes |
| PEER_FUND -> AI_CAPEX_DOUBT | 1, 3 (2) | yes |
| PUB_CREDIT -> CRWV_DEF | 2, 3 (2) | yes |
| AI_CAPEX_DOUBT -> PEER_FUND | 2 (1) | no |
| CRWV_DEF -> AI_CAPEX_DOUBT | 2 (1) | no |
| CRWV_DEF -> NBIS_FUND | 3 (1) | no |
| MKT_DERISK -> CRWV_DEF | 1 (1) | no |
| PRIV_CREDIT -> CRWV_DEF | 3 (1) | no |

Consensus graph: valid. 22 links.
