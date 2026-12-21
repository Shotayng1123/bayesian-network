# Event half: what past defaults did to markets

Built on 21 December 2026. Open `nebius_default_from_episodes.html`.

## Order of work

1. `protocol.md` was written and committed first: the rule for choosing
   episodes, the candidate list, the window, the states and how
   probabilities are counted.
2. A separate research pass checked every candidate's filing date and size
   against sources and looked for other qualifying cases
   (`episodes_verified.md`, `episodes_verified.json`). It did not look at
   prices. That list was committed before the study ran.
3. `fetch_history.py` downloads public price history from 2001.
   `event_study.py` measures each episode as the protocol says
   (`results.md`, `results.json`).
4. `checks.py` was added after the results were seen (`checks.json`).
5. `build_page.py` builds the page.

## Episodes

Nine of the eleven candidates qualified. Chesapeake (2020) and WeWork
(2023) were dropped under rule 2. Sunnova (June 2025) was added by the
check. Adelphia and WorldCom filed 26 days apart and count as one episode,
leaving nine: Enron 2001; Global Crossing, NTL and Adelphia with WorldCom
2002; NRG and Mirant 2003; Calpine 2005; SunEdison 2016; Sunnova 2025.

No bankruptcy or loan default of an AI data-centre or GPU-cloud company of
comparable size was found for 2025 or 2026.

## The network

Nebius default (fixed at "happens") -> market reaction (three states)
-> asset moves.

| State | Rule (high-yield fund's 21-day move, ranked against all such moves since 2001) | Episodes | Share | 90% range |
|---|---|---|---|---|
| Contained | Above the 25th percentile | 5 | 56% | 30% to 79% |
| Credit stress | 5th to 25th percentile | 2 | 22% | 7% to 49% |
| Severe | Below the 5th percentile | 2 | 22% | 7% to 49% |

Asset moves per state are the averages over the episodes in that state.

## Findings

- **Average effect is small and negative for shares.** Over the 21
  trading days after the filing the S&P 500 moved -1.3% on average,
  against +0.7% in an ordinary 21-day period. The Nasdaq moved -1.6%
  against +0.9%. The high-yield fund moved -0.8% against +0.5%.
- **The range is wide.** S&P 500 from -15.0% to +6.0%.
- **Most cases stayed contained.** Five of nine.
- **The two severe cases had other causes at work.** July 2002 (Adelphia
  and WorldCom) fell in a bear market with accounting scandals. July 2003
  (Mirant) coincided with a 72 basis point rise in the 10-year Treasury
  yield.
- **None of the averages can be told apart from an ordinary month.** The
  chance of a gap this large from nine random periods is 20% for the S&P
  500, 21% for the Nasdaq and 9% for high-yield bonds, the closest.
- **The episodes do not predict each other.** Predicting one from the
  other eight is no better than assuming an ordinary month for eight of
  ten assets.

## Limits

- Nine episodes, seven of them from 2001 to 2005.
- The study cannot separate a default from what else was happening.
- The window starts at the filing; moves made earlier in anticipation are
  not counted.
- Named lenders, note holders and customers of Nebius are not modelled.
- The probability that Nebius defaults is not estimated.
- Price series are public to view; their reuse terms were not checked.
  The high-yield and investment-grade series are Vanguard mutual funds,
  and oil is WTI, because those cover every episode.
