"""Combine the three probability debates: apply each judge's choices, check the tables, take the median.
Run:  python3 param_aggregate.py   (writes params.json and params.md)"""
import glob, json, os, statistics as st
H = os.path.dirname(os.path.abspath(__file__)); B = H + "/"
sk = json.load(open(B + "param_skeleton.json")); V = list(sk)
runs, notes = {}, []
for d in sorted(glob.glob(B + "param_run*")):
    k = os.path.basename(d).replace("param_run", "")
    try:
        A = json.load(open(d + "/p1_affirmative.json")); N = json.load(open(d + "/p2_negative.json")); J = json.load(open(d + "/p3_judge.json"))
    except Exception as e:
        notes.append(f"run {k}: not complete ({type(e).__name__})"); continue
    fin = {}; ok = True
    for v in V:
        ch = J.get(v)
        if ch not in ("A", "N"): notes.append(f"run {k}: no valid choice for {v}"); ok = False; break
        src = (A if ch == "A" else N).get(v, {})
        rows = {}
        for key in sk[v]["rows"]:
            x = src.get("rows", {}).get(key)
            if v == "MKT_REACTION":
                if not (isinstance(x, list) and len(x) == 3 and all(isinstance(t, (int, float)) and 0 <= t <= 1 for t in x)): ok = False; notes.append(f"run {k}: bad row {v} {key}"); break
                s = sum(x)
                if abs(s - 1) > 0.011: notes.append(f"run {k}: {v} {key} summed to {s:.3f}, rescaled")
                x = [t / s for t in x]
            else:
                if not (isinstance(x, (int, float)) and 0 <= x <= 1): ok = False; notes.append(f"run {k}: bad row {v} {key}"); break
            rows[key] = x
        if not ok: break
        fin[v] = {"choice": ch, "rows": rows, "reason": src.get("reason", "")}
    if ok:
        runs[k] = fin
        # how far apart were the two debaters?
ks = sorted(runs)
out = {"runs_used": ks, "notes": notes, "nodes": {}}
for v in V:
    rows = {}
    for key in sk[v]["rows"]:
        vals = [runs[k][v]["rows"][key] for k in ks]
        if v == "MKT_REACTION":
            med = [st.median(x[i] for x in vals) for i in range(3)]; s = sum(med); med = [round(m / s, 4) for m in med]
            rows[key] = {"value": med, "low": [round(min(x[i] for x in vals), 4) for i in range(3)], "high": [round(max(x[i] for x in vals), 4) for i in range(3)]}
        else:
            rows[key] = {"value": round(st.median(vals), 4), "low": round(min(vals), 4), "high": round(max(vals), 4)}
    out["nodes"][v] = {"parents": sk[v]["parents"], "rows": rows, "choices": {k: runs[k][v]["choice"] for k in ks}, "reasons": {k: runs[k][v]["reason"] for k in ks}}
json.dump(out, open(B + "params.json", "w"), indent=1)
with open(B + "params.md", "w") as f:
    f.write(f"# Probabilities: median of {len(ks)} debates\n\nJudge's choice per node (A = first proposer, N = challenger):\n\n| Node | " + " | ".join(f"Run {k}" for k in ks) + " |\n|---|" + "---|" * len(ks) + "\n")
    for v in V: f.write(f"| {v} | " + " | ".join(out["nodes"][v]["choices"][k] for k in ks) + " |\n")
    f.write("\n| Node | Given | Median | Lowest | Highest |\n|---|---|---|---|---|\n")
    pc = lambda x: f"{100*x:.1f}%" if x < 0.1 else f"{100*x:.0f}%"
    for v in V:
        for key, r in out["nodes"][v]["rows"].items():
            if v == "MKT_REACTION": f.write(f"| {v} | {key} | " + " / ".join(pc(x) for x in r["value"]) + " | " + " / ".join(pc(x) for x in r["low"]) + " | " + " / ".join(pc(x) for x in r["high"]) + " |\n")
            else: f.write(f"| {v} | {key} | {pc(r['value'])} | {pc(r['low'])} | {pc(r['high'])} |\n")
    if notes: f.write("\nNotes: " + "; ".join(notes) + "\n")
print(open(B + "params.md").read()[:6000])
