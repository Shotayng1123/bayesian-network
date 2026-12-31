"""Compare three single-agent graphs with the three debate graphs, as fixed in protocol.md.
Run:  python3 compare.py   (writes results.json and results.md)"""
import itertools, json, os, re
H = os.path.dirname(os.path.abspath(__file__)) + "/"; M = H + "../mac_event/"
V = "MKT_DERISK PUB_CREDIT PRIV_CREDIT AI_DEMAND NBIS_REV CRWV_DEF NBIS_FUND NBIS_DEF PEER_FUND AI_CAPEX_DOUBT MKT_REACTION".split()
MR = "MKT_REACTION"; card = lambda v: 3 if v == MR else 2

# ---------- reading graphs
def answer(path):
    m = re.findall(r"#answer#(.*?)#answer#", open(path).read(), re.S)
    return frozenset(tuple(x.strip() for x in e.split("->")) for e in re.findall(r"\(([^()]+->[^()]+)\)", m[-1]))
def last_list(path):
    """The last unbroken list of bare '- A -> B' lines: the graph itself, not links quoted in the argument."""
    blocks, cur = [], []
    for line in open(path).read().splitlines() + ["end"]:
        m = re.fullmatch(r"\s*-\s*\(?\s*([A-Z_]+)\s*->\s*([A-Z_]+)\s*\)?\s*", line)
        if m: cur.append(m.groups())
        elif cur and line.strip(): blocks.append(cur); cur = []
    return frozenset(blocks[-1])
def problems(E):
    p = []; par = {v: [a for a, b in E if b == v] for v in V}
    bad = sorted({x for e in E for x in e} - set(V))
    if bad: return ["unknown node: " + ", ".join(bad)]
    if order(E) is None: p.append("cycle")
    if any(len(par[v]) > 3 for v in V): p.append("more than three parents")
    if not par["NBIS_DEF"] or not any(a == "NBIS_DEF" for a, _ in E): p.append("NBIS_DEF lacks a parent or child")
    if not par[MR] or any(a == MR for a, _ in E): p.append("MKT_REACTION has no parent, or has a child")
    if any(not any(v in e for e in E) for v in V): p.append("unconnected node")
    return p
def order(E):
    left, out = set(V), []
    while left:
        free = [v for v in V if v in left and not any(b == v and a in left for a, b in E)]
        if not free: return None
        out += free; left -= set(free)
    return out
def consensus(gs):
    votes = {e: sum(e in g for g in gs) for g in gs for e in g}
    c = {e for e, n in votes.items() if n >= 2}
    for v in V:
        for e in sorted((e for e in c if e[1] == v), key=lambda e: -votes[e])[3:]: c.remove(e)
    return frozenset(c), votes

# ---------- distances
D = lambda a, b: len(a ^ b)
mean = lambda x: sum(x) / len(x)
def gap(A, B):
    across = mean([D(a, b) for a in A for b in B])
    within = mean([D(a, b) for S in (A, B) for a, b in itertools.combinations(S, 2)])
    return across - within, across, within
def splits(A, B):
    G = list(A) + list(B); real = gap(A, B)[0]; gs = []
    for c in itertools.combinations(range(1, 6), 2):  # graph 0 stays on side one: 10 distinct splits
        s = {0, *c}; gs.append(gap([G[i] for i in s], [G[i] for i in range(6) if i not in s])[0])
    return sum(g >= real - 1e-9 for g in gs), len(gs)

# ---------- probabilities
STATES = [dict(zip(V, c)) for c in itertools.product(*[range(card(v)) for v in V])]
def joint(tables):
    """tables[v] = (parents, {'A=yes,B=no': p or [p, p, p]}) -> probability of every state"""
    out = []
    for a in STATES:
        p = 1.0
        for v in V:
            pa, rows = tables[v]
            x = rows[",".join(f"{q}={'yes' if a[q] else 'no'}" for q in pa) or "prior"]
            p *= x[a[v]] if v == MR else (x if a[v] else 1 - x)
        out.append(p)
    return out
def fit(E, J):
    """Closest network with links E to the distribution J: each table is J's own conditional probability."""
    pa = {v: [q for q in V if (q, v) in E] for v in V}; num, den = {}, {}
    for a, p in zip(STATES, J):
        for v in V:
            k = (v, tuple(a[q] for q in pa[v])); den[k] = den.get(k, 0) + p
            num[k + (a[v],)] = num.get(k + (a[v],), 0) + p
    out = []
    for a in STATES:
        p = 1.0
        for v in V:
            k = (v, tuple(a[q] for q in pa[v]))
            p *= num.get(k + (a[v],), 0) / den[k] if den[k] else 0
        out.append(p)
    return out
def reaction(J, ev):
    s = [0.0] * 3
    for a, p in zip(STATES, J):
        if all(a[k] == x for k, x in ev.items()): s[a[MR]] += p
    return [x / sum(s) for x in s]
SC = [("Nebius defaults, cause left open", {"NBIS_DEF": 1}), ("Market-wide funding freeze", {"NBIS_DEF": 1, "MKT_DERISK": 1, "PUB_CREDIT": 1}),
      ("Nebius-specific revenue shortfall", {"NBIS_DEF": 1, "NBIS_REV": 1, "MKT_DERISK": 0, "AI_DEMAND": 0}), ("Private credit pulls back", {"NBIS_DEF": 1, "PRIV_CREDIT": 1, "MKT_DERISK": 0}),
      ("CoreWeave defaults too", {"NBIS_DEF": 1, "CRWV_DEF": 1}), ("Sector-wide AI demand shortfall", {"NBIS_DEF": 1, "AI_DEMAND": 1}), ("No default (baseline)", {"NBIS_DEF": 0})]
R = json.load(open(H + "../event_half/results.json"))["states"]
spx = lambda r: sum(x * R[s]["assets"]["SP500"]["mean"] for x, s in zip(r, ("contained", "credit stress", "severe")))

if __name__ == "__main__":
    P = json.load(open(M + "params.json"))["nodes"]; sk = json.load(open(M + "param_skeleton.json"))
    # one saved market-reaction row sums to 0.9999 after rounding, so those rows are rescaled to 1
    base = joint({v: (P[v]["parents"], {k: ([x / sum(r["value"]) for x in r["value"]] if v == MR else r["value"]) for k, r in P[v]["rows"].items()}) for v in V})
    pruns = []
    for k in "123":
        A, N, J = (json.load(open(f"{M}param_run{k}/{f}.json")) for f in ("p1_affirmative", "p2_negative", "p3_judge"))
        t = {}
        for v in V:
            rows = (A if J[v] == "A" else N)[v]["rows"]
            t[v] = (sk[v]["parents"], {key: ([x / sum(rows[key]) for x in rows[key]] if v == MR else rows[key]) for key in sk[v]["rows"]})
        pruns.append(joint(t))
    deb = [answer(f"{M}structure_run{k}/s3_judge.md") for k in "123"]
    first = [last_list(f"{M}structure_run{k}/s1_affirmative.md") for k in "123"]
    chal = [last_list(f"{M}structure_run{k}/s2_negative.md") for k in "123"]
    single = [answer(f"{H}run{k}/single.md") for k in "123" if os.path.exists(f"{H}run{k}/single.md")]
    arms = {"Debate": deb, "Single agent": single, "First speakers": first}; arms = {n: g for n, g in arms.items() if len(g) == 3}
    con = {n: consensus(g) for n, g in arms.items()}
    assert con["Debate"][0] == {tuple(e) for e in json.load(open(M + "structure_consensus.json"))["consensus"]}, "debate consensus does not reproduce"
    assert max(abs(a - b) for a, b in zip(fit(con["Debate"][0], base), base)) < 1e-12, "fitting the debate network to itself must change nothing"
    name = lambda E: ", ".join(f"{a} -> {b}" for a, b in sorted(E)) or "none"
    res = {"arms": {}, "against_debate": {}, "scenarios": [], "debate_changes": []}; o = ["# Results: single agent against debate", "", "Written by `compare.py`. Rules in `protocol.md`.", ""]
    o += ["## Each side", "", "| Side | Links per run | All valid | In all three runs | In any run | Repeatability | Average distance between runs | Consensus links |", "|---|---|---|---|---|---|---|---|"]
    for n, g in arms.items():
        c, v = con[n]; u = sum(x == 3 for x in v.values()); w = mean([D(a, b) for a, b in itertools.combinations(g, 2)]); bad = [problems(x) for x in g]
        res["arms"][n] = {"links": [len(x) for x in g], "problems": bad, "consensus_problems": problems(c), "unanimous": u, "any": len(v), "within": w, "graphs": [sorted(x) for x in g], "consensus": sorted(c), "votes": {f"{a} -> {b}": k for (a, b), k in sorted(v.items())}}
        o.append(f"| {n} | {' / '.join(str(len(x)) for x in g)} | {'no' if any(bad) or problems(c) else 'yes'} | {u} | {len(v)} | {100*u/len(v):.0f}% | {w:.1f} | {len(c)} |")
    for n in arms:
        if n == "Debate": continue
        g, ac, wi = gap(deb, arms[n]); r, t = splits(deb, arms[n]); a, b = con["Debate"][0], con[n][0]
        rev = [(x, y) for x, y in a if (y, x) in b]
        res["against_debate"][n] = {"across": ac, "within": wi, "splits_at_least_as_large": r, "splits": t, "consensus_only_debate": sorted(a - b), "consensus_only_other": sorted(b - a), "reversed": rev}
        o += ["", f"## {n} against debate: links", "", f"- Average distance across sides {ac:.2f}, within sides {wi:.2f}. Splits with a gap at least as large as the real one: {r} of {t}. " + ("**Difference detected.**" if r == 1 else "**No difference detected.**"),
              f"- Consensus graphs share {len(a & b)} links.", f"- Only in the debate consensus: {name(a - b)}", f"- Only in the other consensus: {name(b - a)}", f"- Drawn in opposite directions: {name(rev)}"]
    o += ["", "## Structure in words (consensus graphs)", "", "| | " + " | ".join(arms) + " |", "|---|" + "---|" * len(arms)]
    for lab, f in [("Root causes", lambda E: [v for v in V if not any(b == v for _, b in E)]), ("Direct causes of the default", lambda E: [a for a, b in sorted(E) if b == "NBIS_DEF"]),
                   ("Direct consequences of the default", lambda E: [b for a, b in sorted(E) if a == "NBIS_DEF"]), ("Direct causes of the market reaction", lambda E: [a for a, b in sorted(E) if b == MR])]:
        o.append(f"| {lab} | " + " | ".join(", ".join(f(con[n][0])) for n in arms) + " |")
    o += ["", "## Every link", "", "| Link | " + " | ".join(arms) + " |", "|---|" + "---|" * len(arms)]
    for e in sorted({e for n in arms for e in con[n][1]}, key=lambda e: (V.index(e[1]), V.index(e[0]))): o.append(f"| {e[0]} -> {e[1]} | " + " | ".join(f"{con[n][1].get(e, 0)} of 3" for n in arms) + " |")
    o += ["", "## Effect on the answer", "", "Chance of a severe market reaction, with the debate network's probabilities fitted to each graph.", "",
          "| Scenario | Debate consensus | " + " | ".join(f"{n} consensus" for n in arms if n != "Debate") + " | Single debate graphs, lowest to highest | Three probability debates, lowest to highest |", "|---|" + "---|" * (len(arms) + 2)]
    fc = {n: fit(con[n][0], base) for n in arms}; fd = [fit(g, base) for g in deb]; fs = {n: [fit(g, base) for g in arms[n]] for n in arms if n != "Debate"}
    pc = lambda x: f"{100*x:.1f}%"
    for sc, ev in SC:
        q = {n: reaction(fc[n], ev) for n in arms}; d = [reaction(j, ev)[2] for j in fd]; pr = [reaction(j, ev)[2] for j in pruns]; spread = max(pr) - min(pr)
        res["scenarios"].append({"scenario": sc, "consensus": q, "sp500": {n: spx(x) for n, x in q.items()}, "debate_graphs_severe": d, "probability_debates_severe": pr, "spread": spread,
                                 "single_graphs_severe": {n: [reaction(j, ev)[2] for j in js] for n, js in fs.items()}, "matters": {n: abs(q[n][2] - q["Debate"][2]) > spread for n in q if n != "Debate"}})
        o.append(f"| {sc} | {pc(q['Debate'][2])} | " + " | ".join(f"{pc(q[n][2])}{' (matters)' if abs(q[n][2]-q['Debate'][2]) > spread else ''}" for n in arms if n != "Debate") + f" | {pc(min(d))} to {pc(max(d))} | {pc(min(pr))} to {pc(max(pr))} |")
    o += ["", "Expected S&P 500 move, %:", "", "| Scenario | " + " | ".join(f"{n} consensus" for n in arms) + " |", "|---|" + "---|" * len(arms)]
    for s in res["scenarios"]: o.append(f"| {s['scenario']} | " + " | ".join(f"{s['sp500'][n]:+.2f}" for n in arms) + " |")
    o += ["", "## What each debate changed", "", "| Debate | Judge's graph equals | Links added to the first speaker's graph | Links removed |", "|---|---|---|---|"]
    for i, (f, c, j) in enumerate(zip(first, chal, deb)):
        w = "first speaker's" if j == f else "challenger's" if j == c else "neither"
        res["debate_changes"].append({"judge_equals": w, "added": sorted(j - f), "removed": sorted(f - j)}); o.append(f"| {i+1} | {w} | {name(j - f)} | {name(f - j)} |")
    json.dump(res, open(H + "results.json", "w"), indent=1); open(H + "results.md", "w").write("\n".join(o) + "\n"); print("\n".join(o))
