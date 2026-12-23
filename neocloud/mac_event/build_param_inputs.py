"""Prepare the probability debate on the consensus graph: a table skeleton and the three prompts.
Run after structure_consensus.py:  python3 build_param_inputs.py"""
import itertools, json, os
H = os.path.dirname(os.path.abspath(__file__)); B = H + "/"
C = json.load(open(B + "structure_consensus.json")); V = C["nodes"]; E = [tuple(e) for e in C["consensus"]]
par = {v: [a for a, b in E if b == v] for v in V}
sk = {}
for v in V:
    rows = {}
    if not par[v]: rows["prior"] = None
    else:
        for combo in itertools.product(["yes", "no"], repeat=len(par[v])):
            rows[",".join(f"{p}={s}" for p, s in zip(par[v], combo))] = None
    sk[v] = {"parents": par[v], "value_is": ("[P(contained), P(credit stress), P(severe)] summing to 1" if v == "MKT_REACTION" else "P(this node = yes)"), "rows": rows, "reason": ""}
json.dump(sk, open(B + "param_skeleton.json", "w"), indent=1)
with open(B + "param_graph.md", "w") as f:
    f.write("# The causal graph (fixed for this debate)\n\n" + "\n".join(f"- {a} -> {b}" for a, b in E) + "\n")
RULES = '''Rules for every number:
- Each number is a probability between 0 and 1 for the horizon of the question (about one month). For a node with no parents, it is the probability that the node is "yes" over that month. For any other node, give one number for each combination of its parents' states, exactly as laid out in the skeleton file.
- For MKT_REACTION give three numbers per row, [contained, credit stress, severe], that sum to 1.
- Use the measured facts in the inputs file wherever they apply, and say which fact you used. In particular: among nine past defaults of comparable companies, all with public credit markets functioning, the market reaction was contained in 5, credit stress in 2 and severe in 2.
- Where no measured fact applies, the number is your judgement. Say so in the reason, and give the reasoning in one or two sentences.
- Do not use 0 or 1 unless the outcome is logically impossible or certain.
- Keep the direction consistent: adding an adverse parent state should not make an adverse outcome less likely unless you explain why.
- Do not change the graph. Do not add or remove nodes, parents or rows.
'''
P = {}
P["p1_affirmative"] = f'''Role: You are the Affirmative Debater, an expert in causality and in credit and equity markets. Your task is to propose the probabilities of a causal network whose structure is already fixed.

Context: You are in a competitive debate. You speak first. A Negative Debater will then critique your numbers and propose revisions, and a Judge will decide, node by node, which version is more plausible.

Task: Read these three files and no others:
- {B}inputs.md (the nodes and the measured facts)
- {B}param_graph.md (the fixed causal graph)
- {B}param_skeleton.json (for every node: its parents and the rows you must fill)

{RULES}
Write two files, and do nothing else:
1. RUNDIR/p1_affirmative.json : a copy of the skeleton with every null replaced by your number (or list of three numbers) and every "reason" filled in. It must be valid JSON with exactly the same keys.
2. RUNDIR/p1_affirmative.md : a short explanation of your overall approach.
Return to me only the word "done".
'''
P["p2_negative"] = f'''Role: You are the Negative Debater, an expert in causality and in credit and equity markets. Your task is to critically evaluate the probabilities proposed by the Affirmative Debater for a causal network whose structure is fixed, identify the flaws (numbers that contradict the measured facts, ignore base rates, are inconsistent across rows, or are overconfident) and offer revised numbers.

Context: You are in a competitive debate. The Affirmative Debater has proposed a full set of numbers. You critique them and produce your own full set. A Judge will then decide, node by node, which version is more plausible.

Task: Read these files and no others:
- {B}inputs.md (the nodes and the measured facts)
- {B}param_graph.md (the fixed causal graph)
- {B}param_skeleton.json (the rows)
- RUNDIR/p1_affirmative.json and RUNDIR/p1_affirmative.md (the Affirmative Debater's numbers and reasons)

{RULES}
Where you find the Affirmative's number sound, keep it and say so. Do not change numbers for the sake of it.

Write two files, and do nothing else:
1. RUNDIR/p2_negative.json : the full skeleton filled with your numbers and reasons, valid JSON with exactly the same keys.
2. RUNDIR/p2_negative.md : your critique.
Return to me only the word "done".
'''
P["p3_judge"] = f'''Role: You are the Judge, a neutral evaluator. You do not take part in the debate and you do not propose numbers of your own. You assess only the factual accuracy and logical rigour of the two sets of probabilities, and you decide, for each node, which set is more plausible.

Context: The Affirmative Debater proposed probabilities for a causal network with a fixed structure, and the Negative Debater critiqued them and proposed revised ones.

Task: Read these files and no others:
- {B}inputs.md (the nodes and the measured facts)
- {B}param_graph.md (the fixed causal graph)
- RUNDIR/p1_affirmative.json and RUNDIR/p1_affirmative.md
- RUNDIR/p2_negative.json and RUNDIR/p2_negative.md

For each node choose the Affirmative's version ("A") or the Negative's version ("N") of that node's whole table. Judge by: agreement with the measured facts; sensible base rates for a one-month horizon; consistency across rows; no unexplained 0 or 1.

Write two files, and do nothing else:
1. RUNDIR/p3_judge.json : a JSON object with one key per node and the value "A" or "N", for example {{"MKT_DERISK": "A", "PUB_CREDIT": "N", ...}}. All eleven nodes must appear.
2. RUNDIR/p3_judge.md : your reason for each choice, one or two sentences per node.
Return to me only the word "done".
'''
for k, v in P.items(): open(B + "prompts/" + k + ".md", "w").write(v)
for r in (1, 2, 3): os.makedirs(B + f"param_run{r}", exist_ok=True)
print("rows to fill:", sum(len(n["rows"]) for n in sk.values()), "| parents:", {v: par[v] for v in V})
