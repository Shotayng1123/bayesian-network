# Stage 5, agent 3: causal judge (final graph G2)

Input: the shared brief, graph G1, and the two debaters' replies.
Asked to: decide link by link between the two versions, add nothing new,
and say "direction not settled" where the files do not settle it.

**Check by code on this reply.** The reply says "Ten of the 19 links are
FIRM". Its own table marks 11 links FIRM, and `out/edge_support.md` shows 11
pairs found by all five algorithms on both daily and weekly data. The
correct figure is 11, not ten.

## Reply (verbatim)

**G2: ordinary trading days** (aff = affirmative, neg = negative)

| Link | Status | Flag | Version | Reason |
|---|---|---|---|---|
| SOX → NBIS | DIRECTED | FIRM | both agree | Both methods give this direction; SOX may proxy AI-hardware demand |
| NBIS → CRWV | DIRECTED | FIRM | aff | Both methods give this direction; neg's shared-factor objection is reasoning-only and untestable here |
| SP500 → NASDAQ | DIRECTED | FIRM | both agree | Both methods agree; constituents overlap |
| VIX → NASDAQ | DIRECTED | FRAGILE | aff, with neg's flag | Both methods agree; weekly 2 of 5 |
| SP500 / VIX | DIRECTION NOT SETTLED | FIRM | neg | Methods give opposite directions |
| NVDA / NASDAQ | INDEX ARITHMETIC | FIRM | neg | Nasdaq contains NVDA; methods give opposite directions |
| SOX / NASDAQ | INDEX ARITHMETIC | FRAGILE | neg | Chip stocks sit inside Nasdaq; methods give opposite directions |
| NVDA / SOX | INDEX ARITHMETIC | FRAGILE | neg | SOX contains NVDA; weekly 0 |
| SOX / SP500 | COMMON CAUSE (risk appetite) | FRAGILE | both agree | FCI `<->`; weekly 1 |
| SP500 / HY | COMMON CAUSE (risk appetite) | FRAGILE | both agree | FCI `<->`; weekly 2 |
| HY / VIX | COMMON CAUSE (risk appetite) | FRAGILE | both agree | FCI `<->`; weekly 3 |
| HY / IG | COMMON CAUSE (credit and rate factors) | FIRM | both agree | FCI `<->` |
| UST10Y / IG | COMMON CAUSE (rate expectations) | FIRM | neg | FCI `<->`; aff's arrow overrode FCI |
| UST10Y / HY | COMMON CAUSE (rate expectations) | FIRM | neg | Same |
| IG / UST2Y | COMMON CAUSE (rate expectations) | FIRM | both agree | FCI `<->` |
| UST2Y / UST10Y | COMMON CAUSE (rate expectations) | FIRM | both agree | Methods give opposite directions |
| GOLD / USD | COMMON CAUSE (dollar/macro) | FIRM | both agree | FCI `<->` |
| GOLD / UST2Y | COMMON CAUSE (rate expectations) | FRAGILE | both agree | Weekly 0 |
| BRENT / USD | DIRECTION NOT SETTLED | FRAGILE | neg | FCI `o->` only rules out USD → BRENT; weekly 0 |

**PATHS OUT OF NBIS:** CRWV only. CRWV has no outgoing directed link, so nothing else is reachable — not SP500, NASDAQ, HY, IG, Treasuries, GOLD, BRENT, USD or VIX.

**THREE STATEMENTS FOR THE AUDIENCE**

1. **What G2 establishes:** which variables move together on 363 ordinary days. Ten of the 19 links are FIRM. Only four arrows are supported by both methods; the methods give different marks for 14 pairs (the code-checked figure, not the 13 in the negative's reply).
2. **What it does not establish:** that a Nebius default would stay contained. "NBIS reaches only CRWV" describes days with no default, and the common-cause labels are hypotheses, not findings.
3. **What must come from other evidence:** the default channel itself — lender and bondholder exposures, customer and supplier contracts, and past credit-event episodes. Same-day price data cannot supply these.
