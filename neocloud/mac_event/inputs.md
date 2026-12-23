# Inputs

## The question
If Nebius Group defaults, what happens to major asset classes over about one
month? The task here is the causal structure around that default.

## Causal graph nodes V

Ten nodes are yes/no. Each refers to the horizon of the question: causes are
conditions that arise before the default, consequences arise after it.

| Node | Meaning when "yes" |
|---|---|
| MKT_DERISK | Investors cut risk across markets at once: a broad sell-off in shares and credit |
| PUB_CREDIT | Public credit markets are shut to lower-rated borrowers: no new high-yield bonds or convertible notes can be sold |
| PRIV_CREDIT | Private credit funds and asset-backed lenders pull back from new lending |
| AI_DEMAND | Demand for AI computing across the sector falls short of what was expected |
| NBIS_REV | Nebius's own revenue falls short of its plan |
| CRWV_DEF | CoreWeave, the other large listed GPU-cloud company, defaults on its debt |
| NBIS_FUND | Nebius cannot raise the new funding its plan needs |
| NBIS_DEF | Nebius defaults: a missed payment, a distressed exchange or a bankruptcy filing |
| PEER_FUND | Lenders stop funding other GPU-cloud companies |
| AI_CAPEX_DOUBT | Investors come to doubt that spending on AI infrastructure will continue at the planned pace |

One node has three states:

| Node | States |
|---|---|
| MKT_REACTION | How broad markets move in the 21 trading days after a Nebius default. **contained**: lower-rated credit moves within its ordinary range. **credit stress**: lower-rated credit has a bad month (5th to 25th percentile of all months). **severe**: one of its worst months (below the 5th percentile), with shares falling sharply |

## Metadata I: facts

**Nebius, from its third-quarter 2026 results release and shareholder
letter (12 November 2026):**
- Debt about $14.2 billion at 30 September 2026, mostly convertible notes;
  cash $7.4 billion.
- Interest expense $112.5 million in the quarter (a year earlier: $14.7
  million). Income from operations $50.4 million. Adjusted EBITDA $465.8
  million. Net loss $37.5 million.
- Revenue $980.8 million in the quarter; 2026 guidance at the low end of
  $3.0 to 3.4 billion.
- Capital spending about $7.3 billion in the quarter; guidance about $27
  billion for 2026 and $40 to 45 billion for 2027.
- The company expects customer prepayments and asset-backed financing to
  cover 75 to 85% of 2027 capital spending. It raised $5.75 billion of
  convertible notes in August 2026, a $775 million asset-backed facility in
  July 2026 and a $3.5 billion senior secured facility in October 2026.
- Named customers include Microsoft and Meta. Named supplier: NVIDIA.
- No credit rating was found.

**Past defaults of comparable companies** (nine bankruptcies since 2001 of
companies that built capital-intensive infrastructure on at least $10
billion of debt in a booming sector; measured, see the project's episode
study):
- In the 21 trading days after the filing: market reaction was contained in
  5 of 9, credit stress in 2 of 9, severe in 2 of 9.
- S&P 500 moved -1.3% on average (ordinary 21 days: +0.7%), from -15.0% to
  +6.0%. None of the averages can be told apart statistically from an
  ordinary month.
- In all 9, public credit markets were functioning in the three months
  before the filing (the high-yield fund's move was above the 25th
  percentile). None happened during a market-wide funding freeze.
- The defaulter's own sector index, relative to the S&P 500, moved between
  -20 and +10 percentage points; on average -1.3.
- No bankruptcy or loan default of a comparable AI data-centre or GPU-cloud
  company was found for 2025 or 2026.

**On ordinary trading days** (430 days of prices, four runs of a causal
discovery method): Nebius's share price is moved by the semiconductor index
and moves with CoreWeave's. No link was found from Nebius's share price to
the S&P 500, the Nasdaq, credit or Treasury yields.
