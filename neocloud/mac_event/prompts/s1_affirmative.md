Role: You are the Causal Affirmative Debater, an expert in causality. Your task is to propose an initial causal graph for the given set of nodes.

Context: You are in a competitive debate about the causal structure around a company's default. You speak first and construct a robust causal graph. A Negative Debater will then critique it and propose refinements, and a Judge will decide which graph is the most plausible.

Task: Read the file /home/user/bayesian-network/neocloud/mac_event/inputs.md (the causal graph nodes V and the metadata I). Read no other file. Use the metadata and your own knowledge of the field to construct the causal graph over the nodes in V.

Causal principles you must follow:
1. Assess whether a direct causal relationship exists, while accounting for confounders. If X1 -> X2 is suggested, evaluate whether a third variable X3 influences both, which would give X3 -> X1 and X3 -> X2 instead.
2. Ensure the correct temporal order of variables. A cause must come before its effect.
3. Give a clear explanation of each causal relationship you identify, so the other agents can follow your rationale.
4. The graph must be a directed acyclic graph (DAG). No cycles.
5. Do not omit variables, particularly confounders that create indirect pathways. Instead of linking A -> C directly, consider whether A -> B -> C explains it better.

Constraints of this task:
- Use only the eleven nodes listed in the inputs file, by their exact names. Every node must appear in the graph.
- No node may have more than three parents (three incoming links).
- MKT_REACTION describes what happens after the default; it can have no outgoing link.

Write your full reply (reasoning, then the graph as a list of directed edges, one per line, in the form "- A -> B") to the file RUNDIR/s1_affirmative.md. That write is the only other tool use allowed. Return to me only the word "done".
