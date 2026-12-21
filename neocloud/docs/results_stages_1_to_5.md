# Results so far: stages 1 to 5

> **Correction, 21 December 2026.** This run used a data table with a date
> error. A fixed time offset was applied to timestamps, so in
> daylight-saving months the oil and dollar series were dated one day early
> and every Friday was dropped (363 rows where there should be 430). The
> script is fixed and the algorithm outputs in `docs/edge_support.md` have
> been regenerated on the corrected table. The agent transcripts in
> `transcripts/` and the findings below were produced on the faulty table
> and are kept as a record only. The run that replaces them is in
> `mac_strict/`.

Run on 21 December 2026. Decisions taken by the project owner: the company
is Nebius Group; the horizon is short term; data is whatever can be had from
public sources; the agents are Claude models; the MAC build runs beside the
design's six-agent engine as a comparison.

## What was done at each stage

| # | Stage | Who decided | Record |
|---|---|---|---|
| 1 | Question | Person | Above |
| 2 | Variables and data | Person (public sources), assembled by code | `docs/data_sheet.md`, `src/fetch_data.py` |
| 3 | Algorithm choice | Three agents: propose, challenge, judge | `transcripts/01` to `03` |
| 4 | Graph from data | Code | `src/discover.py`, `docs/edge_support.md` |
| 5 | Challenge the graph | Three agents: propose, challenge, judge | `transcripts/04` to `07` |

## Findings

1. **The algorithm debate chose FCI, with DirectLiNGAM as a cross-check.**
   Reason: no macro or sentiment variable is measured, so hidden common
   causes are near-certain, and FCI is the only candidate that allows them.
2. **Which variables move together is stable; which way the arrows point is
   not.** All 19 links in the FCI graph were also found by the other four
   algorithms on daily data. 11 of the 19 were found by all five on weekly
   data as well. But FCI and DirectLiNGAM give the same direction for only
   4 of the 19.
3. **On ordinary days, Nebius is a receiver.** The semiconductor index moves
   Nebius, and Nebius moves CoreWeave. No algorithm-supported link runs from
   Nebius to the S&P 500, Nasdaq, credit, Treasuries, gold, oil or the
   dollar.
4. **That is not evidence a default would stay contained.** The 363 days
   contain no default. The default channel has to come from other evidence:
   who holds the debt, which customers prepaid, the supplier, and past
   credit events.
5. **The agents made two counting errors, both caught by code.** One reply
   said the methods disagree on 13 pairs (14 is correct); one said ten links
   are firm (11 is correct). The corrections are noted at the top of the
   transcripts. Numbers quoted by agents are checked by code before use.

## Where this run departs from the MAC paper

- **Step 1 of the plan was skipped.** The build was not first checked on
  one of the paper's own datasets.
- **The agents are separate Claude sessions run in sequence**, each given
  only the files named in its transcript. The paper used AutoGen 0.2.
- **The code stage is a fixed script** that runs all five candidates. In
  the paper an agent writes the code for the chosen algorithm.
- **Each agent was given a computed data profile** (spread, tail weight,
  skew, day-to-day correlation) in addition to the variable descriptions
  and five sample rows.
- **The second debate had to label every link's basis** and was barred from
  adding links without saying so. The paper's debate has no such rule.
- **One run only.** The stability test (repeat runs with reworded prompts
  and a second model) has not been done.

## Not done yet

- Stage 6: attach the default event (inputs collected in
  `docs/nebius_facts.md`).
- Stage 7: grade every edge; stability test.
- Stage 8: probabilities and link strengths.
- Stage 9: impact per asset.
- Stage 10: replay on past episodes; comparison with the six-agent engine
  and with a single agent.
