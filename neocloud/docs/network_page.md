# The Nebius default network page

`nebius_default_network.html` is one self-contained file. Open it in a
browser. Built by `src/build_network_page.py` from
`src/network_template.html` and `out/link_strengths.json`.

## Boxes

| Box | States | Points to | Market driver it moves |
|---|---|---|---|
| Funding access | Open, Tight, Shut | Debt service | none |
| Revenue ramp | On plan, Delayed | Debt service | none |
| Debt service | Affordable, Strained, Not affordable | Nebius default | none |
| Nebius default | No default, Default | Peer contagion, AI spending doubt, Credit market stress | Nebius shares |
| Peer contagion | None, Moderate, Severe | none | CoreWeave shares |
| AI spending doubt | None, Moderate, Severe | Broad risk-off | Semiconductor index |
| Credit market stress | None, Moderate, Severe | Broad risk-off | High-yield bonds over Treasuries |
| Broad risk-off | None, Moderate, Severe | none | VIX |

The chain of boxes follows the project owner's description: too much debt,
interest that cannot be afforded, default, consequences, index prices. The
structure is judgement, not a result of the discovery stage. Stage 5 found
no link from Nebius to the broad market on ordinary days, so the
consequence boxes cannot come from that data.

## How each number is set

- **Probabilities.** None is estimated. Each row starts at equal weights,
  or at 100% "None" where that follows from the box's definition (no
  default means no contagion from it). The page opens with "Nebius default"
  fixed at "Default".
- **Shock sizes.** A rule on the sample, not a default estimate: moderate
  is the driver's 5th-percentile 21-trading-day move, severe its worst.
- **Driver-to-asset links.** Each asset is regressed on the five drivers
  together over 363 trading days. A coefficient with a t-statistic below 2
  in size is set to zero.
- **Credit driver.** The high-yield fund's return with the effect of the
  3-year Treasury yield change removed, using the fund's published
  effective duration of 3.14 years (iShares, 17 December 2026), held
  constant.
- **Result.** Every combination of states is listed with its probability
  and summed exactly.

Fixing a box sets it by hand and cuts its incoming links; boxes upstream
are not updated.

## Known weaknesses

- The fit for Treasury yields, investment-grade bonds, gold, oil and the
  dollar is below 0.3, so those results carry little information.
- Daily relations are applied to a one-month shock.
- The range shown covers the scenarios only, not ordinary variation.
- The worst one-month moves in the sample fall in October and November
  2026, so the "severe" sizes reflect that one episode.
