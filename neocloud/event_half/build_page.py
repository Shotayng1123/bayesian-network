"""Build nebius_default_from_episodes.html from results.json and checks.json."""
import json, os, datetime
H = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(os.path.join(H, "results.json"))); C = json.load(open(os.path.join(H, "checks.json")))
V = json.load(open(os.path.join(H, "episodes_verified.json")))
dropped = [{"company": e["company"], "why": "; ".join(k for k, v in e["rules"].items() if v != "meets")} for e in V if e["part"] == "A" and not e["qualifies"]]
html = open(os.path.join(H, "page_template.html"), encoding="utf8").read()
html = html.replace("__DATA__", json.dumps({"R": R, "C": C, "dropped": dropped})).replace("__BUILT__", datetime.date.today().strftime("%-d %B %Y"))
open(os.path.join(H, "nebius_default_from_episodes.html"), "w", encoding="utf8").write(html)
print("written", len(html))
