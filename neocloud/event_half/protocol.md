# Event half for the Nebius case: protocol

Written on 21 December 2026, before any market move in the episodes below
was calculated. The commit that adds this file predates the commit that
adds results.

## Question

If Nebius Group defaults, what happens to the S&P 500, the Nasdaq, US
Treasury yields and other major asset classes over about one month?

## Why past episodes

Four runs of a multi-agent causal discovery method on daily prices gave no
path from Nebius to the broad market, because the data contain no default
(`../mac_strict/README.md`). The effect of a default has to be measured on
occasions when a comparable company did default.

## Rule for choosing episodes

An episode qualifies if all of these hold:

1. **Event with a public date.** A bankruptcy filing (US Chapter 11 or the
   equivalent), dated by the filing.
2. **Same kind of company.** It built capital-intensive infrastructure,
   funded largely by debt, in a sector that was in an investment boom at
   the time.
3. **Same order of size.** Debt or total liabilities of at least $10
   billion at the filing, in the dollars of the day. Nebius reported about
   $14.2 billion of debt at 30 September 2026.
4. **US market reference.** Its securities traded in the US.
5. **Not a bank or other financial firm.** Those fail through a different
   mechanism.

Episodes are kept even where fraud was also revealed; they are flagged.

## Candidate list (to be verified against sources before use)

Dates and sizes below are from memory and are **not yet verified**. A
separate check confirms each filing date and liability figure from a
source, and drops any episode that fails the rule.

| Company | Sector boom | Filing date (to verify) | Flag |
|---|---|---|---|
| Enron | Merchant energy and trading | 2 December 2001 | Fraud |
| Global Crossing | Fibre networks | 28 January 2002 | |
| NTL | Cable and fibre | May 2002 | |
| Adelphia | Cable | 25 June 2002 | Fraud |
| WorldCom | Telecom and fibre | 21 July 2002 | Fraud |
| NRG Energy | Merchant power | May 2003 | |
| Mirant | Merchant power | July 2003 | |
| Calpine | Merchant power | December 2005 | |
| SunEdison | Solar development | 21 April 2016 | |
| Chesapeake Energy | Shale | 28 June 2020 | Pandemic period |
| WeWork | Shared offices | 6 November 2023 | |

The check also searches for any qualifying default in 2025 or 2026,
including any AI data-centre or neocloud company.

## Measurement, fixed in advance

- **Window.** From the last close before the filing to the close 21
  trading days after it. If the filing was on a non-trading day, the next
  trading day counts as day 1.
- **Run-up.** The 21 trading days before the filing are reported
  separately, since a filing is often expected.
- **Overlap.** If a filing falls within 21 trading days after an earlier
  one on the list, the two are treated as one episode dated by the
  earlier filing.
- **Assets.** S&P 500, Nasdaq Composite, VIX, US Treasury 2-year and
  10-year yields, a high-yield bond fund, an investment-grade bond fund,
  gold, crude oil, the US dollar index. One public series per asset that
  covers every episode.
- **Normal benchmark.** Every 21-trading-day move of the same series from
  the first episode's year to the present. Each episode's move is reported
  with its percentile in that distribution.
- **States.** Each episode is put in one of three states by the
  percentile of the high-yield fund's move in the window: *contained*
  (above the 25th percentile), *credit stress* (5th to 25th), *severe*
  (below the 5th). The thresholds are fixed here.
- **Probabilities.** The share of episodes in each state, with a range
  that reflects the small count.
- **Asset moves per state.** The average and the range across the
  episodes in that state, with the count shown.

## What this cannot give

- The probability that Nebius defaults.
- Effects on named lenders or customers.
- Certainty: the count of episodes is small, and each happened in its own
  market conditions.
