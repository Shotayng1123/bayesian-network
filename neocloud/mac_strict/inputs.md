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
2025-06-18,-0.0207,-1.1289,0.9392,0.5226,0.1289,-0.0309,0.1509,0.0741,-0.54,0.3265,0.091,-1.46,0.0,-1.0
2026-03-13,4.4444,1.5531,-1.5906,0.0454,-0.9304,-0.6078,-0.1892,-0.3691,-1.3021,2.6328,0.6197,-0.1,-3.0,1.0
2026-08-31,-1.3767,0.7805,1.4738,0.5685,-0.1195,-0.3328,0.0878,-0.1317,-0.115,1.3126,-0.2712,0.49,0.0,2.0
2026-11-18,0.8686,-4.2167,-2.9374,0.1028,0.4163,-0.2305,0.0261,0.3983,-3.2554,-1.2859,0.3569,-0.9,0.0,-3.0
2026-11-25,-2.6931,-0.0822,-3.9916,-0.6547,-0.6244,-0.2546,0.1177,0.4806,0.6127,3.4518,-0.135,1.93,-2.0,-6.0
```
