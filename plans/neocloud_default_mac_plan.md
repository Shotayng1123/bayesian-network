# Plan: "What if a neocloud company defaults?" with the MAC approach

Status: plan only. Nothing here has been run. Written 21 December 2026.

"MAC" is the framework in *Multi-Agent Causal Discovery Using Large Language
Models* (Le, Xia, Chen; arXiv 2407.15073). Notes on the paper are in
`references/README.md`.

Every variable, source and episode named below is a **proposal to verify**.
No fact about any neocloud company is asserted in this plan.

## What MAC gives us and what it does not

| Need | MAC | Where it comes from in this plan |
|---|---|---|
| A graph among variables we have data for | Yes: Debate-Coding Module, then Meta-Debate Module | Steps 4 and 5 |
| A link from an event that has not happened to those variables | No: it learns only from rows of data | Step 6 |
| A rule for which edges to trust | A judge agent decides | Step 7 replaces the judge's verdict with evidence grades |
| Probabilities | No | Step 8 |
| Index profit and loss | No | Step 9, the existing factor-to-index half |
| Evidence it works on financial data | No: five non-financial datasets of 5 to 20 variables | Steps 1 and 10 |

## Presentation requirement

This case will be presented to a large audience. The flow must be clear at
every stage and must not be a black box. Two rules follow:

1. **Every stage shows who decided.** One of four: a person, an agent
   (which only proposes), code, or a cited source. No stage is decided by
   an agent alone.
2. **Every stage leaves something the audience can read.** A table, a
   transcript, a piece of code with its output, or a chart with its
   sources.

### The flow on one page

| # | Stage | Input | Who decides | What the audience sees |
|---|---|---|---|---|
| 1 | Fix the question | The question in words | Person | Question card: event, states, horizon, target assets |
| 2 | Choose variables and data | Candidate list | Person, from public sources | Data sheet: each series, its source, start date, licence status |
| 3 | Pick the discovery algorithm | Data sheet and sample rows | Agents propose; the choice and reason are recorded | Debate transcript and the algorithm chosen |
| 4 | Draw the graph from data | Full data table | Code | Graph G1, the code that made it and its output |
| 5 | Challenge the graph | G1 | Agents propose changes | Graph G2 with a change list: every edge added or removed, and why |
| 6 | Attach the default event | Filings, analog episodes, market pricing | Cited sources | Link table: each event link with its source |
| 7 | Grade every edge | G2 and the link table | Rule (grades A to D) | Edge table: grade, evidence, and how often the edge appeared across repeated runs |
| 8 | Put numbers on it | Data table, analog episodes | Code | Each number with its sample size and fit |
| 9 | Compute the impact | The finished network | Code | Impact per asset with a range, split by route |
| 10 | Test it | Analog episodes | Code | Predicted against actual, per episode |

### Target assets

Requested: S&P 500, Nasdaq, US Treasuries and other major asset classes,
limited to those with publicly available time series.

"Publicly viewable" and "free to use in a tool or a presentation" are
different. The design document's licence review (section 9.5, read on
17 December 2026) already found that some public series carry restrictions.

| Asset | Candidate series | Status |
|---|---|---|
| US Treasury yields | US Treasury daily par yield curve; Federal Reserve H.15 | US government publications. Terms to verify |
| S&P 500 | S&P Dow Jones Indices | Design 9.1: on FRED only 10 years of daily data, restricted and copyrighted; needs a licence. A public substitute is to verify |
| Nasdaq | Nasdaq Composite or Nasdaq-100 | Source and terms to verify |
| US high-yield credit spread | ICE BofA US High Yield OAS | Design 9.1: copyrighted; FRED carries the last 3 years only |
| US investment-grade spread | ICE BofA US Corporate OAS | Design 9.1: copyrighted |
| Oil | Brent spot, EIA series RBRTE | Design 9.5: open, public domain |
| US dollar | Federal Reserve H.10 exchange rates | Terms not checked (design 9.1) |
| Equity volatility | Cboe VIX | Cboe terms not checked (design 9.1) |
| Gold | To choose | Source and terms to verify |

Until a series is confirmed, it stays out of the data table. The first
task in step 2 is to settle this table.

## Steps

### Step 0. Fix the question

Write down, before any agent runs:

- **The event.** What counts as "default": a missed payment, a distressed
  exchange, or a bankruptcy filing. One named company or any company in a
  defined group.
- **The states of the root.** For example: no default, default with
  orderly restructuring, default with disorderly liquidation.
- **The horizon.**
- **The target assets.** Requested: S&P 500, Nasdaq, US Treasuries and
  other major asset classes with public time series (table above).
- **The cause label** under the Cambridge taxonomy. The skill already has a
  `credit_event.json` template (nodes: event, risk, rates) as a starting
  point.

### Step 1. Rebuild MAC and check it on the paper's own data

The paper's page states no code link, so the pipeline has to be rebuilt.

- Tools the paper names: AutoGen 0.2 for the agents, causal-learn for the
  algorithms.
- Run it on one or two of the paper's small datasets (Cancer, Earthquake or
  Survey) and compare with the paper's reported scores.
- Purpose: know that our build behaves like the paper's before trusting it
  on new data.

### Step 2. List the variables and write their descriptions

MAC's agents work from metadata. Patel et al. (2026) found a small model
scored 0.293 with names only and 0.842 with full descriptions, so each
variable gets a name, a unit, a definition and a source.

Candidate variable groups (proposals; data availability to verify):

- The neocloud company itself: bond price or credit spread, share price.
- Its lenders: private-credit vehicles, banks with disclosed exposure.
- Its suppliers: GPU and server makers.
- Its customers and peers: large cloud providers, other neoclouds.
- Related assets: data-centre property, power utilities.
- Broad market: high-yield technology credit spread, semiconductor index,
  US equities, equity volatility, US 10-year yield.

Keep the list to about 10 to 15 variables. The paper's largest dataset has
20.

### Step 3. Build the data table

MAC needs a table with one row per observation.

- Use weekly changes, as the first network does.
- **Limit to record:** MAC was not tested on time series. Weekly changes
  are treated as independent rows, which is an assumption.
- **Limit to check:** the listing history of neocloud securities may be
  short. The number of usable weeks decides which algorithms can run at
  all.
- Leave weeks inside any stress episode out of the fit, as the first
  network does.

### Step 4. Debate-Coding Module

As in the paper:

1. Three agents see the metadata and a small sample of rows (the paper's
   example uses five) and debate which discovery algorithm suits the data.
2. A fourth agent writes, runs and debugs the code on the full table.

The paper does not name the candidate algorithms it gives the debaters.
Proposal: the ones it uses as baselines (PC, FCI, GES, DirectLiNGAM, Exact
Search). FCI is the one that allows for hidden common causes.

Output: graph G1, from data.

### Step 5. Meta-Debate Module

As in the paper:

1. G1 is turned into an edge list and given to the agents.
2. Affirmative agent proposes a graph; negative agent critiques and revises
   it, including proposing common causes; judge picks one.
3. One round. The paper found one round is enough for most datasets.

Output: graph G2, among market variables in ordinary weeks.

### Step 6. Attach the event

A default that has not happened is not a column in the table, so MAC
cannot place it. Use the design's method for events with few precedents:

- **Structural decomposition.** Event to a measurable quantity (debt
  outstanding and who holds it; contracted spending with suppliers; share
  of customers' capacity), each from filings or official data, then to a
  price response with a published estimate.
- **Wider reference class.** Past defaults of large, capital-intensive
  borrowers in a fast-growing sector, as analog episodes. The list of
  episodes is to be proposed and agreed before any calculation.
- **Market pricing.** What credit spreads and options already price.

### Step 7. Grade every edge; do not accept the judge's graph as final

This is where we depart from MAC, and it is the defence against the
instability findings (Wu et al. 2025: LLMs should not decide whether an
edge exists or its direction).

- Each edge in G2 and each event link from step 6 gets a grade A to D by
  the design's table. Grade D, "LLM reasoning only", is excluded.
- **Stability test.** Run steps 4 and 5 several times, with reworded
  prompts and a second model, and record how often each edge appears. An
  edge that comes and goes is reported as unstable. The number of runs is a
  choice to make.
- Edges found by the algorithm but with no written mechanism go to review,
  not into the network.

### Step 8. Probabilities and link strengths

- **Root probability.** Counted by code from a comparison group, with a
  90% range. Proposal for the group: published default rates for borrowers
  of the same rating and sector. Agents may propose the group and the
  source; they do not set the number.
- **Market links.** Each node estimated on all its parents together, on
  ordinary weeks.
- **Event links.** Average move in the analog episodes of the same state,
  with the number of cases shown.

### Step 9. Compute the answer

Feed the network into the existing engine: enumerate every scenario, add
ordinary variation, report averages, percentiles and results per outcome
for each index, then hedge sizing.

### Step 10. Test it

- **Replay.** Run the network on the analog episodes as if before the
  event, and compare with what happened.
- **MAC against simpler alternatives.** On the same table, compare G2 with
  (a) the best single algorithm alone and (b) one well-prompted agent. The
  design already says the multi-agent engine must earn its place this way.
- **End-to-end check.** Move the root from its mildest to its most severe
  state and confirm the indices move materially.
- Flag the question as "novel" in the report, with wider ranges and the
  sensitivity shown first.

## Order of work

1. Step 0 (decisions below).
2. Steps 1 to 3: rebuild, variable list, data table.
3. Steps 4 and 5 with the stability test from step 7.
4. Step 6, then grading in step 7.
5. Steps 8 to 10.

## Decisions needed before starting

1. One named company, or any company in a defined group? Which definition
   of default?
2. Horizon.
3. For the S&P 500, Nasdaq and credit spreads: use a licensed source, or
   a public substitute once one is confirmed.
4. Which LLMs may be used for the agents.
5. Whether the MAC build replaces the six-agent engine in section 6.7 for
   this case, or runs beside it as a comparison.
