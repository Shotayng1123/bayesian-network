# Shared brief given to every agent

## The question
"What if Nebius Group (a listed GPU-cloud, or "neocloud", company) defaults?"
Horizon: short term (about one month). Targets: S&P 500, Nasdaq, US
Treasuries and other major asset classes.

This stage does not model the default. It only learns how the market
variables below relate to each other on ordinary trading days.

## The data
363 rows. One row = change from one trading day's close to the next,
1 April 2025 to 18 December 2026. No missing values.

| Name | Description | Unit |
|---|---|---|
| NBIS | Nebius Group share price | % log return |
| CRWV | CoreWeave share price (the other listed neocloud) | % log return |
| NVDA | NVIDIA share price (main GPU supplier) | % log return |
| SOX | PHLX Semiconductor index | % log return |
| NASDAQ | Nasdaq Composite index | % log return |
| SP500 | S&P 500 index | % log return |
| HY | US high-yield corporate bond ETF (HYG) price | % log return |
| IG | US investment-grade corporate bond ETF (LQD) price | % log return |
| GOLD | Gold ETF (GLD) price | % log return |
| BRENT | Brent crude oil front futures | % log return |
| USD | US Dollar Index (DXY) | % log return |
| VIX | Cboe Volatility Index | change in points |
| UST2Y | US Treasury 2-year yield | change in basis points |
| UST10Y | US Treasury 10-year yield | change in basis points |

## Data profile (computed by code)
```
         std  excess_kurtosis  skew  lag1_autocorr
NBIS    7.57              2.5  0.67           0.02
CRWV    7.77              1.7  0.48           0.07
NVDA    3.32             15.1  1.53          -0.09
SOX     3.33              3.4 -0.02          -0.09
NASDAQ  1.57              9.2  0.59          -0.03
SP500   1.19             12.7  0.43          -0.03
HY      0.33             18.8  0.12          -0.10
IG      0.43              2.5 -0.49          -0.04
GOLD    1.86              3.5 -0.78           0.00
BRENT   3.42              4.0 -1.00          -0.04
USD     0.43              1.8 -0.52          -0.03
VIX     2.40             19.3 -0.13          -0.12
UST2Y   5.54              1.8 -0.16          -0.03
UST10Y  5.09              0.3 -0.03          -0.01
```

## Five sample rows (drawn at random by code)
```
date,NBIS,CRWV,NVDA,SOX,NASDAQ,SP500,HY,IG,GOLD,BRENT,USD,VIX,UST2Y,UST10Y
2025-05-06,5.0789,6.241,-0.2463,-1.0379,-0.87,-0.7723,-0.0764,0.1965,2.7639,-1.6712,0.3721,1.12,-5.0,-6.0
2025-10-15,-1.827,3.7912,-0.1112,2.9503,0.6567,0.4018,0.3223,0.0,1.7184,-1.3825,-0.4057,-0.17,2.0,2.0
2025-10-27,16.68,9.8151,4.995,4.5756,2.9872,2.0087,0.5181,0.3371,-3.1593,-2.3632,-0.2631,-1.51,0.0,0.0
2025-12-15,-7.7632,-8.2729,0.723,-0.6155,-0.5957,-0.1598,0.0496,0.118,0.091,-0.9204,-0.2544,0.76,-1.0,-1.0
2026-05-28,8.2723,2.4536,0.7731,0.9945,0.9059,0.5737,0.1247,0.3025,1.0423,-1.7873,-0.1111,-0.55,-1.0,-3.0
```
