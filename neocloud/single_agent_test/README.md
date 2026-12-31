# Does the debate beat a single agent?

Run on 31 December 2026. Rules: `protocol.md`, saved before the runs.
Numbers: `results.md`, written by `compare.py`.

## Answer

No sign that it does. The two methods give different networks, but the
debate's network is the less repeatable of the two, and repeating the debate
with the same prompts gave a different network from the one agreed on 23
December. There is no known true network, so this test cannot say which one
is right.

| | Single agent | Debate, same day | Debate, 23 December |
|---|---|---|---|
| Agent sessions | 3 | 9 | 9 |
| Tokens reported | 235,498 | 803,251 | not recorded |
| Links found in all three runs, of all links found | 19 of 23 (83%) | 14 of 27 (52%) | 17 of 27 (63%) |
| Links in the agreed network | 21 | 19 | 22 |
| Links shared with the single agent's agreed network | | 15 | 17 |
| Links shared with the 23 December agreed network | 17 | 15 | |

## What the runs show

1. **The two sides differ** by the rule fixed in advance: the real split has
   the largest gap of all 10 possible splits. With three runs a side that is
   the strongest result available, and it happens by chance 1 time in 10.
2. **The debate does not reproduce itself.** By the same rule, the debates of
   23 and 31 December also differ. The prompts, inputs and model were the
   same. What changed (date, session environment, or chance) is not known.
3. **The judge chose the challenger's graph in all six debates**, link for
   link. In practice the debate's result is the second speaker's rewrite.
4. **Twelve links appear in all nine final graphs.** They cover the credit
   and revenue causes of the default, the step from the default to peers
   losing funding, and market-wide de-risking acting on the market directly.
5. **Most of the disagreement is about timing.** Runs differ on whether the
   CoreWeave default and the doubt about AI spending come before or after
   the Nebius default. `../mac_event/inputs.md` does not say. All three single
   agents call CoreWeave's timing a judgement in their own text.

## Does it change the answer?

The 23 December probabilities were fitted to each network, so only the links
differ. Chance of a severe market reaction:

| Scenario | Single agent | Debate, same day | Debate, 23 December | By the rule |
|---|---|---|---|---|
| Nebius defaults, cause left open | 14.8% | 14.3% | 19.8% | does not matter |
| Market-wide funding freeze | 40.2% | 40.8% | 46.6% | does not matter |
| Nebius-specific revenue shortfall | 8.1% | 8.0% | 11.5% | does not matter |
| Private credit pulls back | 11.4% | 18.2% | 24.7% | matters |
| CoreWeave defaults too | 31.5% | 33.0% | 34.9% | matters |
| Sector-wide AI demand shortfall | 28.3% | 20.3% | 36.2% | matters |

"By the rule" compares the single agent with the same-day debate. The
CoreWeave row passes only because its yardstick is small (1.2 points).

The probabilities were made for the 23 December links. Fitting them to other
links loses information, so the lower figures in the first two columns are
not evidence that the risk is lower.

## The tool was run on these networks

The skill zip (v0.1.4, not in this repository) was run on the three agreed
networks. `export_spec.py` writes them in its format.

- Its own 27 tests pass.
- It read all three 11-box networks (3,072 combinations each) and gave the
  same asset moves as `compare.py`. S&P 500 given a default: -0.65% (single
  agent), -0.58% (same-day debate), -1.13% (23 December).
- The zip contains no agent step, debate or single. It starts from a
  template; the one for credit events has three boxes.
- Its keyword classifier finds no match for "What if a neocloud company
  defaults?", "What if a large corporate defaults on its debt?" or "What if
  Nebius goes bankrupt?". Its instructions tell the assistant to classify by
  reading in that case.
- It conditions on one box only. "Nebius defaults and funding is frozen"
  cannot be shown as a scenario.
- At 11 boxes its network drawing is too small to read at normal page width.
- It marks every range as too narrow, because the specs carry no ordinary
  market variation.

## A flaw this exposed in the existing network

The "no default" case uses the asset moves measured after past defaults. It
gives oil +7.9% and the 10-year yield -8 basis points, where an ordinary
21-day period since 2001 shows +1.0% and -0.1. The S&P 500 shows +0.3%
against +0.7%. "No default" rows should use the ordinary-month figures.

## Departures and limits

- The same-day debate was added after the single-agent results were seen,
  because those results could not be told apart from an effect of the date.
  The addendum in `protocol.md` was saved before it ran.
- Agent logs were not available on disk. The three single agents and one
  challenger were asked instead: each named Claude Fable 5.2 and only its
  permitted files. The number of tool calls of every other agent matches the
  files its prompt allowed.
- Each of those four also saw a few general messages about the project's
  method, but no earlier results or graphs.
- Three runs a side is a small sample, on one question.
- The graphs share one model. Agreement between runs is not accuracy.
