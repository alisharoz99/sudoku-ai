# Decisions
| Decision | Why | Alternative | Trade-off |
|---|---|---|---|
| Flat list of 81 cells | Simple indexing and copying | 9x9 list | Row/column math needed |
| Naive DFS as baseline | The brief asks for it | Random guessing | Very slow on some inputs |
| MRV + forward checking | Fails early | AC-3 | Weaker pruning than AC-3, simpler code |
| Greedy best-first, h = total candidates | Shows informed search | A* | Path cost is meaningless here (every solution fills all empty cells); uses more memory than DFS |
| Two logic rules | Explainable hints | Pairs, X-wing | Cannot finish every puzzle |
| Node limit 200,000 | Stops runaway search | Time limit | Nodes mean different things per solver |
| CLI | Frontend is optional | Streamlit | Less visual |
