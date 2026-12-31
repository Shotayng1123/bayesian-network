# Event network for the Nebius default, built by multi-agent debate

Built on 23 December 2026. Open `nebius_default_causes.html`.

The Nebius default is a middle node here. Causes sit above it,
consequences below it, and the last node is how markets react. Marking
"Nebius defaults = Yes" makes the network work backward to the likely
causes and forward to the consequences.

## Order of work

1. `protocol.md`, `inputs.md` and the prompts were written and committed
   before any agent ran.
2. **Structure.** Three independent debates following the Meta-Debate
   Module of the MAC paper (arXiv 2407.15073, Algorithm 1): proposer,
   challenger, judge, one round. `structure_consensus.py` checks each final
   graph by code and keeps a link found in at least two of three.
3. **Probabilities.** Three more debates in the same roles on the fixed
   structure. `param_aggregate.py` applies each judge's choices and takes
   the median. The paper has no such step.
4. **Asset moves.** Measured on nine past defaults (`../event_half/`).
5. `check_inference.py` recomputes the page's arithmetic independently
   (`scenarios.md`).

All agents were Claude Fable 5.2 at high effort.

## Structure result

**Repeated on 31 December 2026 with the same prompts, the debate gave a
different network: 15 of these 22 links came back.** See
`../single_agent_test/README.md`.

All three graphs were valid. 22 links in the consensus: 17 were in all
three graphs and 5 in two. Five other links appeared in one graph only and
were left out (`structure_consensus.md`).

- One root: sector-wide AI demand. Market-wide de-risking has it as a
  parent but can also arise on its own.
- Nebius defaults through two parents: its own revenue shortfall, and
  losing funding access (which public credit, private credit and revenue
  feed).
- The default reaches markets through two consequences: peers losing
  funding, and doubt about AI spending. There is no direct link from the
  default to the market reaction.
- Market-wide de-risking reaches the market reaction directly.

## Scenarios with the starting numbers

See `scenarios.md`. In short:

| Scenario | Contained | Credit stress | Severe | S&P 500 |
|---|---|---|---|---|
| Nebius defaults, cause left open | 56% | 24% | 20% | -1.1% |
| Market-wide funding freeze | 18% | 36% | 47% | -3.9% |
| Nebius-specific revenue shortfall | 68% | 21% | 11% | -0.3% |
| Private credit pulls back | 51% | 25% | 25% | -1.6% |
| CoreWeave defaults too | 38% | 27% | 35% | -2.6% |
| Sector-wide AI demand shortfall | 36% | 28% | 36% | -2.8% |
| No default (baseline) | 75% | 19% | 5% | +0.3% |

Given a default with the cause left open, the most likely contributors are
Nebius losing funding (78%) and a Nebius revenue shortfall (71%); private
credit pulling back is at 30%, AI demand at 20%, market-wide de-risking at
18%.

## What is judgement and what is measured

- **Judgement:** every probability in the network. They are the median of
  three debates; the lowest and highest are shown on the page.
- **Measured:** the asset move for each market reaction, and the 5 / 2 / 2
  split of past defaults that the agents were told to respect. With the
  cause left open the network gives 56 / 24 / 20, close to the measured
  56 / 22 / 22, because the agents tuned their tables to match it. That
  agreement is by construction, not a test.
- **Not supported by data:** the market-wide freeze branch. None of the
  nine past defaults happened during one (`../event_half/results_causes.md`).

## Departures and incidents

- Only the paper's Meta-Debate Module applies, because the event nodes
  have no data table. The paper's data module was run separately on market
  prices (`../mac_strict/`).
- The judge selected the challenger's graph in all three structure runs. An
  earlier version of this page said that run 2 matched neither graph; that
  was a counting error in `structure_consensus.py`, corrected on 31 December
  2026. The network did not change.
- In the probability debates, several agents wrote helper scripts to a
  shared scratch folder at the same time and two of them overwrote each
  other's file. Both reported it and say they recomputed their figures in
  private folders. One saw a screen of the other's script output. The runs
  are therefore not perfectly independent.
- Agents were told to read only named files. That was not enforced.
- Temperature could not be set.
