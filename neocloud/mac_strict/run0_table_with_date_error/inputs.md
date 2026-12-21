# Inputs (as defined in section 3.1 of the MAC paper)

## Causal graph nodes V
NBIS, CRWV, NVDA, SOX, NASDAQ, SP500, HY, IG, GOLD, BRENT, USD, VIX, UST2Y, UST10Y

## Metadata I
The dataset has 363 observations. Each observation is the change in each
variable from one US trading day's close to the next, between 1 April 2025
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
2025-05-06,5.0789,6.241,-0.2463,-1.0379,-0.87,-0.7723,-0.0764,0.1965,2.7639,-1.6712,0.3721,1.12,-5.0,-6.0
2025-10-15,-1.827,3.7912,-0.1112,2.9503,0.6567,0.4018,0.3223,0.0,1.7184,-1.3825,-0.4057,-0.17,2.0,2.0
2025-10-27,16.68,9.8151,4.995,4.5756,2.9872,2.0087,0.5181,0.3371,-3.1593,-2.3632,-0.2631,-1.51,0.0,0.0
2025-12-15,-7.7632,-8.2729,0.723,-0.6155,-0.5957,-0.1598,0.0496,0.1179,0.091,-0.9204,-0.2544,0.76,-1.0,-1.0
2026-05-28,8.2723,2.4536,0.7731,0.9945,0.9059,0.5737,0.1247,0.3025,1.0423,-1.7873,-0.1111,-0.55,-1.0,-3.0
```
