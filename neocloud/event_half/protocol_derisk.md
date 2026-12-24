# Measuring market-wide de-risking: rule fixed before calculation

Written on 24 December 2026, before running `derisk_study.py`.

- **Blocks.** The history from 2 January 2001 is cut into consecutive,
  non-overlapping blocks of 21 trading days.
- **A de-risking block.** The S&P 500's move over the block is in the
  lowest 10% of all blocks, and the high-yield fund's move over the same
  block is in the lowest 25% of all blocks. Both, so that it is a sell-off
  in shares and credit together.
- **What is measured.** For the block that follows a de-risking block: the
  market reaction state (by the high-yield fund's move, with the same
  thresholds as the episode study: above the 25th percentile contained, 5th
  to 25th credit stress, below the 5th severe) and the move of each asset.
  The same is measured after all other blocks, for comparison.
- **Also reported.** How often a de-risking block occurs.
