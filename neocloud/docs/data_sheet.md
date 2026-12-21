# Data sheet: neocloud default case

Built on 21 December 2026 by `src/fetch_data.py`. The downloaded data is not
stored in this repository; the script rebuilds it.

- **Rows:** 430 trading days, 31 March 2025 to 18 December 2026. The start is
  set by CoreWeave's listing (first close 28 March 2025).
- **One row** is the change from one trading day's close to the next.
- **Daily, not weekly.** All series are US-traded or US end-of-day, so closes
  line up. A weekly table (90 rows) is built too, as a check.

| Name | What it is | Unit of change | Source | Status |
|---|---|---|---|---|
| NBIS | Nebius Group N.V. share price (Nasdaq: NBIS), adjusted close | % (log) | Yahoo Finance chart data | Public to view; Yahoo terms not checked |
| CRWV | CoreWeave, Inc. share price, adjusted close. The other listed neocloud | % (log) | Yahoo Finance | As above |
| NVDA | NVIDIA Corporation share price. Main GPU supplier | % (log) | Yahoo Finance | As above |
| SOX | PHLX Semiconductor index | % (log) | Yahoo Finance (^SOX) | As above; index owned by Nasdaq |
| NASDAQ | Nasdaq Composite index | % (log) | Yahoo Finance (^IXIC) | As above; index owned by Nasdaq |
| SP500 | S&P 500 index | % (log) | Yahoo Finance (^GSPC) | As above; index owned by S&P Dow Jones Indices |
| HY | US high-yield corporate bonds, by the iShares iBoxx $ High Yield ETF (HYG), adjusted close | % (log) | Yahoo Finance | As above. A fund price, used in place of a credit-spread index |
| IG | US investment-grade corporate bonds, by the iShares iBoxx $ Investment Grade ETF (LQD), adjusted close | % (log) | Yahoo Finance | As above |
| GOLD | Gold, by SPDR Gold Shares (GLD) | % (log) | Yahoo Finance | As above |
| BRENT | Brent crude oil front futures | % (log) | Yahoo Finance (BZ=F) | As above |
| USD | US Dollar Index (DXY) | % (log) | Yahoo Finance (DX-Y.NYB) | As above; index owned by ICE |
| VIX | Cboe Volatility Index, close | index points | Cboe, VIX_History.csv | Published by Cboe; terms not checked |
| UST2Y | US Treasury 2-year par yield | basis points | US Treasury, daily par yield curve rates | US government publication |
| UST10Y | US Treasury 10-year par yield | basis points | US Treasury, daily par yield curve rates | US government publication |

## Correction

Until 21 December 2026 the script dated each Yahoo bar with one fixed time
offset. In daylight-saving months that put the oil and dollar bars on the
day before and dropped every Friday, giving 363 rows. Dates are now taken
in the exchange's own time zone.

## Limits

- **Licence.** "Public to view" is not "free to reuse". Only the two
  Treasury series come from a government publication. Index levels belong to
  their publishers. Before the results are shown outside, the price series
  should be re-pulled from a licensed source.
- **Sample.** 430 days cover one period, in which AI-related shares rose
  strongly. Relations measured here may not hold in a different regime.
- **Nebius credit.** No public time series of Nebius bond prices or credit
  spreads was found, so the company enters through its share price only.
- **Treasuries** are yields, not bond returns. A fall in yield is a gain for
  the holder.
