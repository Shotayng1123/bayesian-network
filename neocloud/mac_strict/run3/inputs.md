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
2025-04-23,4.9095,7.7663,3.7901,3.8866,2.47,1.6524,0.5013,0.443,-2.4271,-1.9767,0.9257,-2.12,5.0,-1.0
2025-07-30,1.7505,-5.5299,2.1197,0.8247,0.1486,-0.125,-0.2114,-0.3752,-1.7424,1.0017,1.036,-0.5,8.0,4.0
2025-10-06,-2.404,-0.6998,-1.1148,2.8498,0.705,0.364,0.0247,-0.3232,1.867,1.4462,0.3983,-0.28,2.0,5.0
2026-08-18,-7.8993,-12.9013,-2.37,-5.1084,-1.3421,-0.6906,-0.1006,0.1324,-1.7263,0.1649,0.01,0.65,0.0,-1.0
2026-11-12,-4.0822,14.9714,-1.6116,4.9592,1.1906,0.9458,-0.2595,-0.8022,-3.9964,4.6242,0.9153,-0.76,13.0,12.0
```
