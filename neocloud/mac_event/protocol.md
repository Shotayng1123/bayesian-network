# Event network for the Nebius default, built by multi-agent debate: protocol

Written on 23 December 2026, before any agent was run.

## Aim

A network in which the Nebius default is a middle node: root causes above
it, consequences below it, and a final node that says how markets react.
A user fixes "Nebius defaults = yes"; the network then works backward to
which causes are likely and forward to the consequences.

## What comes from where

| Part | Source |
|---|---|
| The list of nodes | Set here, from the project owner's list of possible causes plus one addition (sector-wide AI demand) |
| The links between nodes | The debate protocol of the MAC paper (Le, Xia, Chen; arXiv 2407.15073), section 3.2, Algorithm 1 |
| The probabilities | A second debate in the same three roles. The paper has no such step; this is an extension, and its numbers are judgement |
| What each market reaction does to asset prices | Measured on nine past defaults (`../event_half/results.md`) |

## Why only the paper's Meta-Debate Module

The paper's full method starts with a statistical algorithm run on a data
table that has a column for every node. The event nodes here (a funding
freeze, a default) have no such table. So only the Meta-Debate Module
applies: Affirmative builds a graph from the nodes and metadata, Negative
critiques and revises it, Judge picks the more plausible graph, one round.
The paper tests this module on its own ("single MDM"). The data module was
already run four times on the market variables (`../mac_strict/`).

## Agents

Each agent is a separate session of Claude Fable 5.2 at high effort, given
only the files named in its prompt. Temperature cannot be set.

## Nodes

See `inputs.md`. Eleven nodes. Ten are yes/no; the market reaction has
three states.

## Structure: runs, validity and consensus

1. Three independent runs of the debate.
2. A run's final graph is **valid** if, checked by code: every link joins
   two listed nodes; there is no cycle; no node has more than three
   parents; "Nebius defaults" has at least one parent and at least one
   child; "Market reaction" has at least one parent and no child; no node
   is left unconnected. An invalid run is repeated, at most twice.
3. **Consensus graph:** a link is kept if it appears with the same
   direction in at least two of the three valid runs.
4. The consensus graph must itself be valid. If a node ends up with more
   than three parents, the links found in fewer runs are dropped first. If
   the consensus is still invalid, two more runs are added and a link is
   kept if it appears in at least three of five. No more than five runs.
5. Every run and the vote on every link are reported, including links that
   did not make the consensus.

"A good answer" here means a valid graph that most runs agree on. It does
not mean a graph that gives any particular result for markets.

## Probabilities

1. Three independent runs of a debate on the consensus graph. Affirmative
   proposes every number with a reason; Negative critiques and gives
   revised numbers; Judge chooses, node by node, one of the two versions.
2. The starting value on the page is the **median** of the three judges'
   choices. The lowest and highest are shown beside it.
3. Agents are given the measured facts in `inputs.md` and told to use them
   where they apply. All other numbers are their judgement and are labelled
   so on the page.

## Use

The page fixes "Nebius defaults = yes" as an observation. A user can change
any probability. A root cause set to 0% drops out.

## Check against measurement

The network's expected S&P 500 move given a default is shown next to the
average and range measured on the nine past defaults.
