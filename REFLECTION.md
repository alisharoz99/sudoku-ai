# Reflection
## Observed limitations (from results/summary.md)
- Naive backtracking hit the node limit on 1 of 20 hard puzzles.
- On easy puzzles CSP was slightly slower than naive: bookkeeping costs more than it saves.
- Best-first expanded fewer nodes than CSP on hard inputs but took much longer per node.
- The two logic rules solved only 14 of 20 hard puzzles and not the very hard one.
- Only one very hard puzzle and 20 seeds per level: a small sample.
## Future work
AC-3, naked pairs, least-constraining-value ordering, more hard puzzles.
## Lessons learned
(Each member writes their own.)
