# Reference notes

Papers are listed with what was read and how far it was checked.
"Read" means the page text was read directly. "Summary" means the figures
came from a machine summary of the page and should be checked against the
PDF before being quoted.

## Multi-agent causal discovery

### MAC: Multi-Agent Causal Discovery Using Large Language Models
Le, Xia, Chen (Tsinghua University). arXiv 2407.15073, v3 of 24 February
2025. https://arxiv.org/abs/2407.15073

- **Structure (read).** Two modules.
  - Debate-Coding Module: three agents debate which statistical causal
    discovery algorithm suits the data, using the metadata and a small
    sample of rows; a fourth agent writes, runs and debugs the code.
  - Meta-Debate Module: an affirmative agent proposes a graph, a negative
    agent critiques and revises it, a judge picks the more plausible one.
  - Meta Fusion: the graph from the first module is passed to the second as
    an edge list.
- **Tools (read).** AutoGen 0.2 and causal-learn with default settings.
  Baselines: PC, FCI, Exact Search, GES, DirectLiNGAM, zero-shot prompting,
  ReAct. The candidate algorithms given to the debaters are not named.
- **Data (read).** Five tabular datasets of 5 to 20 variables (Auto, Child,
  Cancer, Earthquake, Survey). None is a time series or financial.
- **Results.** The text claims the best score on 7 of 15 measures and the
  second best on 7 with GPT-4o (read). Table figures: summary only. They
  suggest ordinary algorithms beat MAC on Auto and Earthquake.
- **Debate rounds (read).** One to five rounds were tried; the paper
  concludes one round is enough for most datasets.
- **Limits stated by the authors (read).** "Relies solely on observational
  data, lacking mechanisms for interventional validation"; computational
  overhead is a major challenge.
- **Not covered.** Probabilities, interventions, time-lagged data.
- **Code.** No link stated on the page.

### MaSCoD: A Multi-Agent Framework for Structural-Context-Guided Candidate Causal Graph Generation
Nakada, Nishiura, Splichal. arXiv 2609.19944, 17 September 2026.
https://arxiv.org/abs/2609.19944

- Abstract only read. Agents list candidate third variables and local
  patterns before judging a direct edge. Datasets: Auto-MPG, DWD, Sachs.
  Higher recall and F1 than the version without that step, with more false
  positives.

### Improving Factuality and Reasoning in Language Models through Multiagent Debate
Du, Li, Torralba, Tenenbaum, Mordatch (ICML 2024). arXiv 2305.14325.

- Cited in the design: debate improves factual validity and reduces
  hallucination.

### Wisdom of the Silicon Crowd
Schoenegger, Tuminauskaite, Park, Tetlock (2024). arXiv 2402.19379.

- Cited in the design: a crowd of 12 LLMs was not statistically different
  from 925 human forecasters on 31 binary questions; acquiescence bias;
  simple averaging beat models updating on others' forecasts.

## Instability of LLM causal reasoning

### LLM Cannot Discover Causality, and Should Be Restricted to Non-Decisional Support in Causal Discovery
Wu, Yu, Wu, Tan. arXiv 2506.00844, 1 June 2025.
https://arxiv.org/abs/2506.00844

- **Finding (read).** "LLM performance is highly sensitive to prompt design
  and text quality, and merely supplying observational data does not
  guarantee improved reliability."
- **Position (read).** LLMs "should not participate in determining the
  existence or directionality of causal relationships but can influence the
  search procedure". The final structure must rest on scoring functions or
  constraint tests.
- **Also (read).** Reported scores can be inflated when ground truth leaks
  into prompts.
- **Appendix results: summary only.** Sensitivity to word order, redundant
  text and distance between entities; repeated runs described as unstable.
- **Caveat.** Position paper; its own experiments use small networks.

### Stress-Testing the Robustness of LLM-Based Causal Inference
Patel, Patel, Kumar, Sreeram, Kulkarni. arXiv 2611.03656, 26 August 2026.
https://arxiv.org/abs/2611.03656

- **Finding (read).** With variable names only, GPT-4.1-mini scored 0.293;
  with names, roles, descriptions and causal hints, 0.842.
- **Finding (read).** Most models show higher recall than precision, so
  they propose too many edges.
- **Caveat (read).** One 8-variable medical network (Asia) only. The
  abstract lists six test dimensions; the experiments cover metadata level,
  model choice and the uncertainty penalty. No repeated-run test.

### EconCausal: A Context-Aware Economic Reasoning Benchmark for Large Language Models
Lee et al. (2026). arXiv 2510.07231. https://arxiv.org/abs/2510.07231

- Cited in the design: on 10,490 findings from economics and finance
  journals, 19 models averaged 74.75% on the direction of an effect when
  first shown a related study, 67% to 69% without it, 44% when the example
  pointed the other way, and 19% where the study found no significant
  effect.

### Causal Reasoning and Large Language Models: Opening a New Frontier for Causality
Kiciman, Ness, Sharma, Tan (2023). arXiv 2305.00050.

- Cited in the design: LLM-based methods reach 97% on a pairwise
  causal-direction benchmark; unpredictable failure modes; LLMs reason from
  text metadata, not from the data.

### Causal Order: The Key to Leveraging Imperfect Experts in Causal Inference
Vashishtha et al. (2025). arXiv 2310.15117.

- Cited in the design: asking about two variables at a time cannot separate
  direct from indirect effects.

### Do LLMs Share Human-Like Biases? Causal Reasoning Under Prior Knowledge, Irrelevant Context, and Varying Compute Budgets
arXiv 2602.02983. https://arxiv.org/abs/2602.02983

- Not read. Known from a search summary only.

## Other

### Portfolio Optimisation with Causal Networks
Muthu (2026). arXiv 2611.39911.

- Cited in the design: on 99 US stocks, replacing a correlation matrix with
  a learned causal graph did not improve the Sharpe ratio.
