# Does the debate beat a single agent? Protocol

Written on 31 December 2026, before any single-agent run. The three debate
graphs and the probabilities built on them (`../mac_event/`) already existed
and had been read when these rules were written. `compare.py` was also tried
on them before the single-agent runs, so the first speakers' comparison
(below) was already known.

## Question

The event network's links came from three debates of three agents each (nine
sessions). Would one agent, given the same inputs, have produced the same
links with three sessions?

## What this can and cannot show

There is no known true network for a Nebius default. The test shows whether
the debate **changes** the result and whether it makes the result more
**repeatable**. It cannot show which network is right.

## The two sides

| | Debate (already run) | Single agent (new) |
|---|---|---|
| Runs | 3 | 3, independent |
| Sessions per run | 3 (proposer, challenger, judge) | 1 |
| Inputs | `../mac_event/inputs.md` | the same file, copied unchanged |
| Model | Claude Fable 5.2, high effort | the same |
| Prompt | `../mac_event/prompts/s1` to `s3` | `prompt.md`: the proposer's prompt with the debate wording taken out |
| Validity check and vote | code; a link needs 2 of 3 | the same code and rule |

Each single agent works in its own folder outside the repository that holds
only the inputs file. Its log is checked afterwards for the model used and
the files opened. A run that opened any other project file is discarded and
repeated. An invalid graph is repeated at most twice.

The debates' first speakers also worked alone, on almost the same prompt.
Their three graphs are reported as a second comparison. They are not
independent of the debates, because each debate started from one of them.

## Measures and rules fixed in advance

1. **Links.** Distance between two graphs = number of links found in only
   one of them. Compare the average distance across sides (9 pairs) with
   the average distance within sides (6 pairs). The six graphs can be split
   three against three in 10 ways.
   - *Difference detected*: the real split has the largest gap between
     across and within of all 10.
   - *No difference detected*: otherwise.
   - Even the strongest result happens by chance 1 time in 10, so this test
     cannot reach the usual 1-in-20 bar.
2. **Repeatability.** Links found in all three runs, as a share of all
   links found in any run, for each side. Reported without a pass mark.
3. **Effect on the answer.** The debate network's probabilities are fitted
   to each graph (every table is computed from the debate network's own
   joint distribution, which is the closest fit that graph allows), and the
   seven scenarios are recomputed. Only the links differ.
   - *Matters*: in a scenario, the single-agent consensus moves the chance
     of a severe market reaction by more than the spread between the three
     probability debates in that scenario.
   - *Does not matter*: otherwise.
   - This takes the debate network's probabilities as given, so it measures
     the effect of the links alone.
4. **Structure in words.** Root causes, direct causes of the default, direct
   consequences of the default, direct causes of the market reaction, and
   any link the two sides draw in opposite directions.
5. **What the debate itself changed.** For each debate, links added and
   removed between the first speaker and the judge, and whose graph the
   judge chose.

All results are reported, whichever way they come out.

## Addendum: a control, added after the single-agent results were seen

By the rules above, the three single-agent graphs differ from the debate
graphs. But they also differ from the debates' first speakers, who worked
alone on almost the same prompt eight days earlier. All three first speakers
placed the CoreWeave default before the Nebius default; all three single
agents placed it after. A debate cannot explain a difference between agents
that never debated. Either the prompt wording or the setup (date, session
environment) does.

So the debate is repeated today in the same setup as the single agents:

1. Three new first speakers with the original prompt
   (`../mac_event/prompts/s1_affirmative.md`; only the folder names change),
   each in its own folder outside the repository.
2. If all three place CoreWeave before Nebius, as on 23 December, the setup
   is not the cause, the wording is, and the comparison above stands.
3. If any does not, the setup matters. The challenger and judge stages are
   then run as well, with the original prompts, and the comparison of
   today's debates with today's single agents, by the same rules, becomes
   the main result. The comparison across dates is still reported.

"Before" means the graph has a path from CRWV_DEF to NBIS_DEF; "after" means
a path from NBIS_DEF to CRWV_DEF.
