"""Write each consensus network as a spec file that the event-impact tool (v0.1.4) can read.
Run:  python3 export_spec.py OUTDIR
Each network has the links of one side and the 23 December probabilities fitted to those links (see compare.py)."""
import itertools, json, sys
import compare as c
OUT = sys.argv[1].rstrip("/") + "/"
REPO = "https://github.com/Shotayng1123/bayesian-network/blob/main/neocloud/"
LABEL = {"MKT_DERISK": "Market-wide de-risking", "PUB_CREDIT": "Public credit shut", "PRIV_CREDIT": "Private credit pulls back", "AI_DEMAND": "AI demand falls short", "NBIS_REV": "Nebius revenue shortfall",
         "CRWV_DEF": "CoreWeave defaults", "NBIS_FUND": "Nebius loses funding", "NBIS_DEF": "Nebius defaults", "PEER_FUND": "Peers lose funding", "AI_CAPEX_DOUBT": "AI spending doubt", "MKT_REACTION": "Market reaction"}
ASSET = {"SP500": ("S&P 500", "%"), "NASDAQ": ("Nasdaq Composite", "%"), "HY": ("US high-yield bonds", "%"), "IG": ("US investment-grade bonds", "%"), "GOLD": ("Gold", "%"), "OIL": ("Crude oil", "%"),
         "USD": ("US dollar index", "%"), "VIX": ("VIX, points", "pts"), "UST2Y": ("2-year Treasury yield, bp", "bp"), "UST10Y": ("10-year Treasury yield, bp", "bp")}
ST = [("contained", "Contained"), ("credit_stress", "Credit stress"), ("severe", "Severe")]
def spec(E, J, title):
    nodes = []
    for v in c.V:
        pa = [q for q in c.V if (q, v) in E]; rows = []
        for combo in itertools.product((1, 0), repeat=len(pa)):
            ev = dict(zip(pa, combo)); w = [0.0] * c.card(v)
            for a, p in zip(c.STATES, J):
                if all(a[k] == x for k, x in ev.items()): w[a[v]] += p
            p = [x / sum(w) for x in w]
            if v != c.MR: p = [p[1], p[0]]
            rows.append({"given": {q: "yes" if x else "no" for q, x in ev.items()}, "p": p, "basis": "assumption", "sources": ["DEBATE"],
                         "note": "Agents' judgement of 23 December 2026, fitted to this network's links. Not measured."})
        if v == c.MR:
            st = [{"id": i, "label": l, "shocks": {a: c.R[i.replace("_", " ")]["assets"][a]["mean"] for a in ASSET},
                   "shock_basis": {"basis": "data", "sources": ["EPISODES"], "note": "Average 21-trading-day move in the past defaults that fell in this state"}} for i, l in ST]
        else: st = [{"id": "yes", "label": "Yes"}, {"id": "no", "label": "No"}]
        nodes.append({"id": v, "label": LABEL[v], "kind": "event" if v == "NBIS_DEF" else "channel", "description": "", "parents": pa, "states": st, "cpt": rows})
    return {"meta": {"question": "If Nebius defaults, what happens to major asset classes over about one month?", "category": "", "template": "none", "as_of": "2026-12-31", "horizon": "about one month (21 trading days)",
                     "horizon_end": "2027-01-30", "focus_node": "NBIS_DEF", "baseline_state": "no", "summary": title, "disclaimer": "Model output for discussion; not investment advice."},
            "sources": {"DEBATE": {"title": "Event network for the Nebius default: probabilities", "url": REPO + "mac_event/params.md", "date": "2026-12-23"},
                        "EPISODES": {"title": "Market moves after nine past defaults", "url": REPO + "event_half/results.md", "date": "2026-12-21"}},
            "factors": [{"id": a, "label": l, "unit": u} for a, (l, u) in ASSET.items()], "nodes": nodes,
            "indices": [{"id": a, "label": l, "asset_class": "Market", "currency": "USD", "exposures": {a: 1.0}, "basis": "definition", "sources": [], "note": "The asset is its own factor"} for a, (l, _) in ASSET.items()],
            "portfolio": {"weights": {}}, "hedges": [], "overlaps": [], "actions": {"node": "NBIS_DEF", "by_state": {"yes": [], "no": []}}}
if __name__ == "__main__":
    arms, _ = c.load(); base = c.base_network(); want = {}
    for f, n in (("debate_31dec", c.T), ("single_agent_31dec", c.S), ("debate_23dec", c.O)):
        E = c.consensus(arms[n])[0]; json.dump(spec(E, base, f"Links from: {n}"), open(f"{OUT}{f}.json", "w"), indent=1)
        r = c.reaction(c.fit(E, base), {"NBIS_DEF": 1}); want[f] = {a: sum(x * c.R[i.replace("_", " ")]["assets"][a]["mean"] for x, (i, _) in zip(r, ST)) for a in ASSET}
    json.dump(want, open(OUT + "expected.json", "w"), indent=1)
