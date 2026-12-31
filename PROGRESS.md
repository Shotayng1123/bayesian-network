# Progress

Last updated: 31 December 2026.

## Done

- **Design document, revision 2.7** (49 pages). Sections: classifying the
  question, constructing the network, computing answers, factor-to-index
  P&L, data sources and licences, hedges, validation by episode replay,
  pitfall review, worked examples, build plan, and an appendix describing
  the skill zip (v0.1.4).
- **Case study v2**: US-Iran to the Nikkei 225 (22 pages).
- **Research-format versions** of both documents, with company names,
  personal names, department initials and product names removed
  (20 December 2026).
- **First network accepted as the model for further cases** (18 December
  2026): US-Iran conflict to the Nikkei 225, one-month horizon. It runs as a
  prototype outside the zip and is not validated or approved for use.
- **Literature check on multi-agent causal discovery and on the instability
  of LLM causal reasoning** (20 to 21 December 2026). See
  `references/README.md`.

## Design position as of revision 2.7

- The network is split at the market-factor layer. Factor to index uses
  pricing identities and measured exposures only. Root to factor is where
  the uncertainty is.
- Root-to-factor links come from an offline path-discovery engine with six
  agents (analog historian, news and research reader, market-pricing
  analyst, mechanism economist, red team, citation verifier). Agents
  propose; each edge is graded A to D by rule on its evidence. Grade D
  ("LLM reasoning only") is excluded.
- Probabilities are counted by code from past cases. Agents do not set
  them.
- The six-agent engine is a design proposal. Whether it beats a single
  well-prompted agent is to be tested in the episode replays.

## In progress

- **Second concrete case: "what if a neocloud company defaults?"**, built
  with the MAC multi-agent approach as the starting framework. Plan in
  `plans/neocloud_default_mac_plan.md`. Nothing has been run yet.
  - It will be presented to a large audience, so each stage must show who
    decided (person, agent, code or source) and leave a readable record.
  - Target assets: S&P 500, Nasdaq, US Treasuries and other major asset
    classes with publicly available time series.

## Neocloud case: status on 21 December 2026

- Decisions: Nebius Group; short-term horizon; public data; Claude models
  as agents; MAC build compared with the six-agent engine.
- Stages 1 to 5 run once. Results in
  `neocloud/docs/results_stages_1_to_5.md`.
- An interactive network page exists:
  `neocloud/nebius_default_network.html`, described in
  `neocloud/docs/network_page.md`. Its event probabilities are not
  estimated; only the driver-to-asset links are measured.
- A date error in the download script was found and fixed on 21 December
  2026 (363 rows became 430). The stage 1 to 5 transcripts predate the fix.
- **Strict run of the MAC paper's steps** on the corrected data:
  `neocloud/mac_strict/README.md`. Result: 24 links; Nebius has no outgoing
  link, so the graph passes a Nebius shock to nothing.
- **Four runs of the strict method** compared in
  `neocloud/mac_strict/runs_comparison.md`: 11 of 35 linked pairs are the
  same in all four; Nebius reaches at most CoreWeave.
- **Event half built from past defaults**: `neocloud/event_half/README.md`.
  Nine episodes chosen by a rule fixed in advance. S&P 500 -1.3% on
  average in the 21 days after a filing, against +0.7% normally; five of
  nine contained; no average distinguishable from an ordinary month.
- **Causes of past defaults:** by a rule fixed in advance, all nine
  happened with credit markets functioning; none in a market-wide freeze
  (`neocloud/event_half/results_causes.md`).
- **Event network with causes above the default:**
  `neocloud/mac_event/README.md`. Structure from three agent debates (22
  links, 17 unanimous); probabilities are the agents' judgement; asset
  moves are measured.
- **Debate tested against a single agent** (31 December 2026):
  `neocloud/single_agent_test/README.md`. The single agent was more
  repeatable (83% against 52% of links) at a third of the sessions, and the
  debate did not reproduce its own 23 December network. Most disagreement is
  about whether two boxes come before or after the default.
- Not done: edge grading by agents, Nebius-specific channels (lenders,
  customers), comparison with the six-agent engine.

## Open

- The tool's code and the skill zip are not in this repository.
- The Word documents are not in this repository.
- Two papers found on 21 December (Wu et al. 2025; Patel et al. 2026) are
  not yet cited in the design document.
- Decisions needed before the neocloud case can start are listed at the
  end of the plan.
