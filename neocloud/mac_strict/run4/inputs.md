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
2025-11-10,-1.2024,1.5266,5.6316,2.9722,2.2464,1.5284,0.3355,0.0542,2.6974,0.6735,0.0201,-1.48,3.0,2.0
2026-01-20,-9.0823,-6.1205,-4.4806,-1.6948,-2.4149,-2.0842,-0.2593,-0.6078,3.7138,1.2243,-0.7575,4.23,1.0,6.0
2026-05-26,-3.1741,0.3785,-0.2185,5.3792,1.1782,0.609,0.3373,0.3776,0.0435,-3.8997,-0.1511,0.31,-12.0,-6.0
2026-07-28,-10.183,-5.0557,0.2541,-4.5974,-0.2215,0.2102,0.189,0.3,-1.414,-4.9532,-0.1282,-0.46,-5.0,-4.0
2026-12-16,8.7557,13.4137,3.3488,5.8197,1.4696,1.1627,0.0132,-0.4044,-1.1984,3.5551,0.8477,-1.63,4.0,6.0
```
