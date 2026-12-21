# Stage 3, agent 3: judge (algorithm choice)

Input: the shared brief and the two debaters' replies.
Asked to: choose one primary algorithm and, optionally, one cross-check.

## Reply (verbatim)

DECISION: FCI
CROSS-CHECK: DirectLiNGAM

REASONS:
1. Hidden common causes are the one assumption failure both sides agree on. The affirmative (arg 1) notes no macro, policy or sentiment variable is measured; the negative concedes this and states that "on the confounding issue alone, FCI is the better-justified choice". FCI is the only candidate that does not assume them away.
2. Same-day rows and lag-1 autocorrelations of -0.12 to 0.07 give no time ordering (affirmative arg 2, conceded by the negative). A forced full order can assert unsupported directions, which the negative also concedes.
3. The negative's strongest point (challenge 1) is that Fisher-z assumes Gaussian dependence while 13 of 14 series have excess kurtosis of 1.7 or more. The affirmative admits this as its main weakness. It is why DirectLiNGAM, whose non-Gaussianity assumption fits the profile, is the cross-check: each method covers the other's violated assumption.
4. For a non-black-box presentation, an undetermined mark is safer than a confident arrow that may be an artefact of unmeasured drivers (negative's own stated weakness).

WHAT THE DECISION DOES NOT SETTLE:
- FCI's tests may err under heavy tails with 363 rows, and errors can propagate (negative challenge 2).
- Circles mean "undetermined if the tests were right", not a confidence level (negative challenge 3).
- Index/constituent overlap (SOX-NVDA, NASDAQ-SP500) strains faithfulness for both methods; a two-headed edge there may be a mislabel (negative challenge 4).
- The graph may be too undetermined to trace an NBIS shock (negative challenge 5).
- UST10Y is near-Gaussian, so the cross-check places it weakly.
- Disagreements between the two graphs are reported, not resolved.
- Ordinary trading days only; no effect sizes; says nothing about default behaviour.
