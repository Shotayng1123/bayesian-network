# Inputs (as defined in section 3.1 of the MAC paper)

## Causal graph nodes V
NBIS, CRWV, NVDA, SOX, NASDAQ, SP500, HY, IG, GOLD, BRENT, USD, VIX, UST2Y, UST10Y

## Metadata I
The dataset has 430 observations. Each observation is the change in each
variable from one US trading day's close to the next, between 31 March 2025
and 18 December 2026.

- NBIS: daily % change in the share price of Nebius Group, a listed company that builds and rents out GPU data-centre capacity for AI (a "neocloud").
- CRWV: daily % change in the share price of CoreWeave, another listed neocloud company.
- NVDA: daily % change in the share price of NVIDIA, the main supplier of GPUs.
- SOX: daily % change in the PHLX Semiconductor index.
- NASDAQ: daily % change in the Nasdaq Composite index.
- SP500: daily % change in the S&P 500 index.
- HY: daily % change in the price of a US high-yield corporate bond fund.
- IG: daily % change in the price of a US investment-grade corporate bond fund.
- GOLD: daily % change in the price of gold.
- BRENT: daily % change in the price of Brent crude oil.
- USD: daily % change in the US Dollar Index.
- VIX: daily change, in points, of the Cboe Volatility Index.
- UST2Y: daily change, in basis points, of the US Treasury 2-year yield.
- UST10Y: daily change, in basis points, of the US Treasury 10-year yield.

## Subset of observations S (five rows selected at random)
```
date,NBIS,CRWV,NVDA,SOX,NASDAQ,SP500,HY,IG,GOLD,BRENT,USD,VIX,UST2Y,UST10Y
2025-04-29,-1.0423,1.886,0.2664,-0.9219,0.5466,0.5786,0.2661,0.2307,-0.9787,-2.475,0.232,-0.98,-2.0,-4.0
2025-09-19,5.3676,2.8185,0.2437,-0.734,0.7129,0.4874,0.0369,-0.0805,1.0551,-1.1333,0.2975,-0.25,0.0,3.0
2026-01-07,-4.1034,-0.9799,0.9938,-0.9991,0.1575,-0.3446,-0.0247,0.0724,-0.9606,-1.2266,0.1014,0.63,0.0,-3.0
2026-01-09,0.6454,3.8802,-0.0973,2.6891,0.8116,0.6455,0.0741,0.3622,0.7216,2.1544,0.202,-0.96,5.0,-1.0
2026-10-22,-7.5019,-10.6044,-4.4966,-6.9602,-2.6333,-1.2158,0.1558,1.0314,-2.6608,3.9196,-0.1672,2.35,-16.0,-17.0
```
