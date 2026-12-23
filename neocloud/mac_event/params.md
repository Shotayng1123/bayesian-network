# Probabilities: median of 3 debates

Judge's choice per node (A = first proposer, N = challenger):

| Node | Run 1 | Run 2 | Run 3 |
|---|---|---|---|
| MKT_DERISK | N | N | A |
| PUB_CREDIT | A | N | A |
| PRIV_CREDIT | A | N | A |
| AI_DEMAND | N | N | N |
| NBIS_REV | N | A | A |
| CRWV_DEF | A | N | A |
| NBIS_FUND | A | N | A |
| NBIS_DEF | A | N | N |
| PEER_FUND | A | A | N |
| AI_CAPEX_DOUBT | N | N | A |
| MKT_REACTION | N | N | N |

| Node | Given | Median | Lowest | Highest |
|---|---|---|---|---|
| MKT_DERISK | AI_DEMAND=yes | 30% | 30% | 40% |
| MKT_DERISK | AI_DEMAND=no | 6.0% | 6.0% | 8.0% |
| PUB_CREDIT | MKT_DERISK=yes | 25% | 25% | 30% |
| PUB_CREDIT | MKT_DERISK=no | 1.0% | 1.0% | 1.0% |
| PRIV_CREDIT | MKT_DERISK=yes,AI_DEMAND=yes,CRWV_DEF=yes | 82% | 78% | 90% |
| PRIV_CREDIT | MKT_DERISK=yes,AI_DEMAND=yes,CRWV_DEF=no | 55% | 40% | 60% |
| PRIV_CREDIT | MKT_DERISK=yes,AI_DEMAND=no,CRWV_DEF=yes | 65% | 65% | 75% |
| PRIV_CREDIT | MKT_DERISK=yes,AI_DEMAND=no,CRWV_DEF=no | 20% | 20% | 25% |
| PRIV_CREDIT | MKT_DERISK=no,AI_DEMAND=yes,CRWV_DEF=yes | 68% | 67% | 75% |
| PRIV_CREDIT | MKT_DERISK=no,AI_DEMAND=yes,CRWV_DEF=no | 30% | 25% | 30% |
| PRIV_CREDIT | MKT_DERISK=no,AI_DEMAND=no,CRWV_DEF=yes | 55% | 45% | 55% |
| PRIV_CREDIT | MKT_DERISK=no,AI_DEMAND=no,CRWV_DEF=no | 3.0% | 2.0% | 3.0% |
| AI_DEMAND | prior | 5.0% | 5.0% | 10% |
| NBIS_REV | AI_DEMAND=yes | 70% | 65% | 75% |
| NBIS_REV | AI_DEMAND=no | 20% | 15% | 20% |
| CRWV_DEF | PUB_CREDIT=yes,AI_DEMAND=yes | 6.0% | 6.0% | 6.0% |
| CRWV_DEF | PUB_CREDIT=yes,AI_DEMAND=no | 2.0% | 2.0% | 2.0% |
| CRWV_DEF | PUB_CREDIT=no,AI_DEMAND=yes | 1.5% | 1.2% | 2.0% |
| CRWV_DEF | PUB_CREDIT=no,AI_DEMAND=no | 0.3% | 0.3% | 0.4% |
| NBIS_FUND | PUB_CREDIT=yes,PRIV_CREDIT=yes,NBIS_REV=yes | 95% | 92% | 95% |
| NBIS_FUND | PUB_CREDIT=yes,PRIV_CREDIT=yes,NBIS_REV=no | 80% | 80% | 85% |
| NBIS_FUND | PUB_CREDIT=yes,PRIV_CREDIT=no,NBIS_REV=yes | 40% | 40% | 50% |
| NBIS_FUND | PUB_CREDIT=yes,PRIV_CREDIT=no,NBIS_REV=no | 25% | 20% | 25% |
| NBIS_FUND | PUB_CREDIT=no,PRIV_CREDIT=yes,NBIS_REV=yes | 75% | 65% | 75% |
| NBIS_FUND | PUB_CREDIT=no,PRIV_CREDIT=yes,NBIS_REV=no | 50% | 45% | 50% |
| NBIS_FUND | PUB_CREDIT=no,PRIV_CREDIT=no,NBIS_REV=yes | 15% | 12% | 15% |
| NBIS_FUND | PUB_CREDIT=no,PRIV_CREDIT=no,NBIS_REV=no | 2.0% | 2.0% | 3.0% |
| NBIS_DEF | NBIS_REV=yes,NBIS_FUND=yes | 4.0% | 3.0% | 5.0% |
| NBIS_DEF | NBIS_REV=yes,NBIS_FUND=no | 0.2% | 0.1% | 0.3% |
| NBIS_DEF | NBIS_REV=no,NBIS_FUND=yes | 1.5% | 1.2% | 2.0% |
| NBIS_DEF | NBIS_REV=no,NBIS_FUND=no | 0.1% | 0.1% | 0.1% |
| PEER_FUND | PRIV_CREDIT=yes,CRWV_DEF=yes,NBIS_DEF=yes | 97% | 92% | 97% |
| PEER_FUND | PRIV_CREDIT=yes,CRWV_DEF=yes,NBIS_DEF=no | 92% | 75% | 92% |
| PEER_FUND | PRIV_CREDIT=yes,CRWV_DEF=no,NBIS_DEF=yes | 88% | 70% | 90% |
| PEER_FUND | PRIV_CREDIT=yes,CRWV_DEF=no,NBIS_DEF=no | 55% | 45% | 60% |
| PEER_FUND | PRIV_CREDIT=no,CRWV_DEF=yes,NBIS_DEF=yes | 75% | 72% | 75% |
| PEER_FUND | PRIV_CREDIT=no,CRWV_DEF=yes,NBIS_DEF=no | 55% | 45% | 55% |
| PEER_FUND | PRIV_CREDIT=no,CRWV_DEF=no,NBIS_DEF=yes | 30% | 30% | 40% |
| PEER_FUND | PRIV_CREDIT=no,CRWV_DEF=no,NBIS_DEF=no | 2.0% | 1.0% | 2.0% |
| AI_CAPEX_DOUBT | AI_DEMAND=yes,NBIS_DEF=yes,PEER_FUND=yes | 95% | 93% | 97% |
| AI_CAPEX_DOUBT | AI_DEMAND=yes,NBIS_DEF=yes,PEER_FUND=no | 82% | 80% | 90% |
| AI_CAPEX_DOUBT | AI_DEMAND=yes,NBIS_DEF=no,PEER_FUND=yes | 90% | 85% | 90% |
| AI_CAPEX_DOUBT | AI_DEMAND=yes,NBIS_DEF=no,PEER_FUND=no | 70% | 60% | 70% |
| AI_CAPEX_DOUBT | AI_DEMAND=no,NBIS_DEF=yes,PEER_FUND=yes | 65% | 55% | 70% |
| AI_CAPEX_DOUBT | AI_DEMAND=no,NBIS_DEF=yes,PEER_FUND=no | 25% | 20% | 35% |
| AI_CAPEX_DOUBT | AI_DEMAND=no,NBIS_DEF=no,PEER_FUND=yes | 50% | 35% | 50% |
| AI_CAPEX_DOUBT | AI_DEMAND=no,NBIS_DEF=no,PEER_FUND=no | 5.0% | 4.0% | 5.0% |
| MKT_REACTION | MKT_DERISK=yes,PEER_FUND=yes,AI_CAPEX_DOUBT=yes | 8.2% / 31% / 61% | 5.0% / 30% / 60% | 10% / 32% / 65% |
| MKT_REACTION | MKT_DERISK=yes,PEER_FUND=yes,AI_CAPEX_DOUBT=no | 20% / 40% / 40% | 16% / 40% / 38% | 22% / 44% / 40% |
| MKT_REACTION | MKT_DERISK=yes,PEER_FUND=no,AI_CAPEX_DOUBT=yes | 20% / 40% / 40% | 14% / 40% / 40% | 20% / 42% / 44% |
| MKT_REACTION | MKT_DERISK=yes,PEER_FUND=no,AI_CAPEX_DOUBT=no | 36% / 41% / 23% | 35% / 40% / 20% | 40% / 43% / 25% |
| MKT_REACTION | MKT_DERISK=no,PEER_FUND=yes,AI_CAPEX_DOUBT=yes | 42% / 26% / 32% | 30% / 24% / 26% | 47% / 30% / 40% |
| MKT_REACTION | MKT_DERISK=no,PEER_FUND=yes,AI_CAPEX_DOUBT=no | 68% / 22% / 10% | 57% / 22% / 8.0% | 70% / 27% / 16% |
| MKT_REACTION | MKT_DERISK=no,PEER_FUND=no,AI_CAPEX_DOUBT=yes | 66% / 24% / 10% | 57% / 22% / 10% | 68% / 27% / 16% |
| MKT_REACTION | MKT_DERISK=no,PEER_FUND=no,AI_CAPEX_DOUBT=no | 81% / 17% / 2.0% | 80% / 17% / 1.0% | 82% / 18% / 2.0% |
