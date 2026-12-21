# Strict run of the MAC method on the Nebius case

Run on 21 December 2026, following *Multi-Agent Causal Discovery Using
Large Language Models* (Le, Xia, Chen; arXiv 2407.15073v3), Algorithms 1
to 3. No causal story from the project owner was given to any agent.

## Steps, as in the paper

| Paper step | What was done here | Record |
|---|---|---|
| Inputs V, I, O, S (section 3.1) | 14 variables; their descriptions; 430 daily observations; 5 rows drawn at random | `inputs.md` |
| Debate-Coding Module, phase 1: three agents debate the algorithm, given I and S, pre-prompted with five algorithms | Affirmative chose FCI; Negative argued Exact Search; Judge chose FCI | `prompts/dcm_*`, `replies/dcm_*` |
| Debate-Coding Module, phase 2: a coding agent writes, runs and debugs the code on all of O with causal-learn | Agent wrote `work/executor.py`; FCI with default settings; 19 links found, 16 entries in the binary matrix | `work/` |
| Meta Fusion: matrix to a set of edges (CMD) | Done by a short script | `meta_fusion.py`, `replies/cmd.md` |
| Meta-Debate Module: Affirmative builds a graph from V, I and CMD; Negative critiques and revises; Judge picks one. One round | Affirmative: 18 links. Negative: 24 links. Judge picked the Negative's graph | `prompts/mdm_*`, `replies/mdm_*` |
| Output: final graph | 24 links, no cycles (checked by code) | `final_graph.json`, `final_graph_edges.md`, `mac_network.html` |

The agent prompts follow the paper's Appendix A: a role definition, the
debate context, and the five causal principles (confounders, temporal
order, explanations, no cycles, do not omit variables).

## Where this run could not match the paper

- **Models.** The paper used GPT-4o, DeepSeek-R1 and Gemini 2.0 Flash at
  temperature 0. Here every agent is a Claude model, and the temperature
  could not be set.
- **Agent library.** The paper used AutoGen 0.2. Here each agent is a
  separate session that sees only the files named in its prompt.
- **Exact prompts.** The paper's prompt figure (Figure 6) could not be
  retrieved. The prompts were written from the description in Appendix A.
- **Candidate algorithms.** The paper says the debaters are pre-prompted
  with "3-5" algorithms without naming them. The five baseline algorithms
  it lists were used.
- **Matrix from FCI.** FCI's output is not a plain directed graph. The
  paper does not say how to turn it into a binary matrix. The coding agent
  chose: keep `-->` and `o->` as directed, drop `<->`, put `o-o` in both
  directions.
- **No ground truth.** The paper scores against a known true graph over
  three seeds. There is no true graph here, and this is one run.

## Result

- **Nebius is at the end of the chain.** Eight variables can move it
  (through the semiconductor index and CoreWeave). No link leaves it. Read
  literally, a Nebius default changes no other price.
- **Why.** The method learns from daily prices that contain no default,
  and from what the agents know about ordinary markets. Neither holds
  information about what a default would do.
- **Where the 24 links came from.** 9 are in the algorithm's output with
  the same direction. 8 are links the algorithm found whose direction the
  agents set or reversed. 7 were added by the agents and are not in the
  algorithm's output. One algorithm link (SOX -> GOLD) was dropped.
- **The agents reversed a data-supported direction for Nebius.** The
  algorithm gave NBIS -> CRWV. The agents made it CRWV -> NBIS, on the
  argument that CoreWeave is the larger, more closely followed company.
- **Two agent-supplied links have no support in the data.** Fitted on the
  430 days, HY -> CRWV has a t-statistic of 0.1 and UST10Y -> GOLD of
  -0.7. The Negative called HY -> CRWV a key correction, and the Judge
  accepted it.
- **The debate is not stable.** In an earlier, discarded run on a faulty
  table (`run0_table_with_date_error/`), the first debater argued for
  DirectLiNGAM and the second for FCI. In this run the first argued for
  FCI and the second for Exact Search. The two coding agents also used
  different rules for the `o-o` mark.
- **One thing the debate did catch.** The algorithm judge in the discarded
  run noticed the table had too few rows for its date range. That led to
  finding and fixing a date error in the download script.

## Four runs of the whole method

The method was run three more times (`run2/`, `run3/`, `run4/`) on the same
data. As the paper's "random seeds" imply, each run drew its own five sample
rows; everything else was identical. Full tables: `runs_comparison.md`
(built by `compare_runs.py`).

- **Nebius never reaches the broad market.** In three runs nothing is
  downstream of Nebius. In one run it moves CoreWeave only. In no run does
  it reach the S&P 500, the Nasdaq, credit or Treasuries.
- **About a third of the links are stable.** 35 pairs of variables are
  linked in at least one run. 17 are linked in all four. 11 are linked in
  all four with the same direction.
- **Directions flip between runs.** Six pairs are linked in every run but
  point both ways across runs, including CoreWeave and Nebius.
- **The algorithm choice flipped once.** In all four runs the proposer
  argued FCI and the challenger Exact Search. Three judges chose FCI and
  one chose Exact Search. That one run started from a data graph of 29
  links, where the others started from 16.
- **The challenger won every time.** In all four graph debates the judge
  picked the second speaker's graph.
- **The agents overrode the data on Nebius in the one run where the data
  pointed outward.** Run 3's data graph had NBIS -> NASDAQ. The final
  graph has NASDAQ -> NBIS.
- **The link the challenger added in run 1 is not stable.** HY -> CRWV
  appears in two of four runs.

## Added after the paper's last step

`analyse_final_graph.py` checks the graph for cycles, compares every link
with the algorithm's output, and fits a strength for each link (each
variable regressed on its parents, 430 days). `mac_network.html` shows the
graph and lets a reader move one box and see what follows. The paper's
method stops at the graph; these are additions so it can be read.

## Not done

- The independence tests the graph judge proposed for its own links.
