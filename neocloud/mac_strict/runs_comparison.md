## Per run

| | Run 1 | Run 2 | Run 3 | Run 4 |
|---|---|---|---|---|
| Algorithm debate (proposer / challenger / judge) | FCI / Exact Search / FCI | FCI / Exact Search / FCI | FCI / Exact Search / Exact Search | FCI / Exact Search / FCI |
| Links in the data graph | 16 | 16 | 29 | 16 |
| Links proposed / after challenge | 18 / 24 | 21 / 22 | 26 / 29 | 20 / 23 |
| Judge picked | negative | negative | negative | negative |
| Links in the final graph | 24 | 22 | 29 | 23 |
| No cycles (checked by code) | yes | yes | yes | yes |
| Final links in the data graph, same direction | 9 | 11 | 16 | 10 |
| Final links reversed against the data graph | 4 | 3 | 5 | 3 |
| Final links the data graph left undirected | 1 | 1 | 0 | 1 |
| Final links not in the data graph | 10 | 7 | 8 | 9 |
| What moves Nebius directly | CRWV, SOX | SOX | CRWV, HY, NASDAQ, SOX | CRWV, SOX |
| What Nebius moves directly | nothing | CRWV | nothing | nothing |
| Everything downstream of Nebius | nothing | CRWV | nothing | nothing |

## Per link

35 pairs of variables are linked in at least one run. 11 are linked in all 4 runs with the same direction.

| Pair | Run 1 | Run 2 | Run 3 | Run 4 | Runs with a link | Directions seen |
|---|---|---|---|---|---|---|
| GOLD / USD | USD -> GOLD | USD -> GOLD | USD -> GOLD | USD -> GOLD | 4 | 1 |
| HY / SP500 | SP500 -> HY | SP500 -> HY | SP500 -> HY | SP500 -> HY | 4 | 1 |
| HY / VIX | VIX -> HY | VIX -> HY | VIX -> HY | VIX -> HY | 4 | 1 |
| IG / UST10Y | UST10Y -> IG | UST10Y -> IG | UST10Y -> IG | UST10Y -> IG | 4 | 1 |
| IG / UST2Y | UST2Y -> IG | UST2Y -> IG | UST2Y -> IG | UST2Y -> IG | 4 | 1 |
| NASDAQ / SOX | SOX -> NASDAQ | SOX -> NASDAQ | SOX -> NASDAQ | SOX -> NASDAQ | 4 | 1 |
| NASDAQ / SP500 | SP500 -> NASDAQ | SP500 -> NASDAQ | SP500 -> NASDAQ | SP500 -> NASDAQ | 4 | 1 |
| NBIS / SOX | SOX -> NBIS | SOX -> NBIS | SOX -> NBIS | SOX -> NBIS | 4 | 1 |
| SP500 / VIX | SP500 -> VIX | SP500 -> VIX | SP500 -> VIX | SP500 -> VIX | 4 | 1 |
| USD / UST2Y | UST2Y -> USD | UST2Y -> USD | UST2Y -> USD | UST2Y -> USD | 4 | 1 |
| UST10Y / UST2Y | UST2Y -> UST10Y | UST2Y -> UST10Y | UST2Y -> UST10Y | UST2Y -> UST10Y | 4 | 1 |
| BRENT / UST10Y | BRENT -> UST10Y | BRENT -> UST10Y | UST10Y -> BRENT | BRENT -> UST10Y | 4 | 2 |
| CRWV / NBIS | CRWV -> NBIS | NBIS -> CRWV | CRWV -> NBIS | CRWV -> NBIS | 4 | 2 |
| HY / IG | HY -> IG | HY -> IG | IG -> HY | HY -> IG | 4 | 2 |
| NASDAQ / NVDA | NVDA -> NASDAQ | NVDA -> NASDAQ | NASDAQ -> NVDA | NVDA -> NASDAQ | 4 | 2 |
| NVDA / SOX | NVDA -> SOX | NVDA -> SOX | SOX -> NVDA | NVDA -> SOX | 4 | 2 |
| SOX / SP500 | SP500 -> SOX | SOX -> SP500 | SP500 -> SOX | SP500 -> SOX | 4 | 2 |
| HY / UST2Y | UST2Y -> HY | UST2Y -> HY | - | UST2Y -> HY | 3 | 1 |
| SP500 / UST2Y | UST2Y -> SP500 | UST2Y -> SP500 | UST2Y -> SP500 | - | 3 | 1 |
| NASDAQ / VIX | NASDAQ -> VIX | NASDAQ -> VIX | - | VIX -> NASDAQ | 3 | 2 |
| CRWV / HY | HY -> CRWV | - | HY -> CRWV | - | 2 | 1 |
| CRWV / SOX | SOX -> CRWV | - | - | SOX -> CRWV | 2 | 1 |
| GOLD / UST10Y | UST10Y -> GOLD | - | UST10Y -> GOLD | - | 2 | 1 |
| GOLD / VIX | - | - | VIX -> GOLD | VIX -> GOLD | 2 | 1 |
| NVDA / SP500 | SP500 -> NVDA | - | - | SP500 -> NVDA | 2 | 1 |
| UST10Y / VIX | - | VIX -> UST10Y | VIX -> UST10Y | - | 2 | 1 |
| BRENT / SP500 | - | - | SP500 -> BRENT | - | 1 | 1 |
| CRWV / NASDAQ | - | - | NASDAQ -> CRWV | - | 1 | 1 |
| CRWV / NVDA | - | - | NVDA -> CRWV | - | 1 | 1 |
| GOLD / SOX | - | SOX -> GOLD | - | - | 1 | 1 |
| HY / NBIS | - | - | HY -> NBIS | - | 1 | 1 |
| HY / SOX | - | - | HY -> SOX | - | 1 | 1 |
| IG / SP500 | - | - | SP500 -> IG | - | 1 | 1 |
| NASDAQ / NBIS | - | - | NASDAQ -> NBIS | - | 1 | 1 |
| SP500 / UST10Y | - | - | - | UST10Y -> SP500 | 1 | 1 |
