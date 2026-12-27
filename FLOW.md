# Workflow and architecture
```mermaid
flowchart TD
  F[Puzzle file] --> P[board.parse: validate]
  P -->|solve| S[solvers.solve]
  S --> N[naive DFS] & C[CSP] & B[best-first] & O[CP-SAT]
  P -->|hint / explain| L[logic rules]
  N & C & B & O --> R[grid + status, nodes, time]
  L --> H[value + explanation]
  G[generator] --> S
  G --> M[benchmark.py] --> S
  M --> X[results/]
```
1. The CLI reads the file and `parse` rejects wrong length, characters or duplicates.
2. `solve` runs the chosen method, counts nodes and measures time.
3. Hints apply the logic rules to current candidates; no search is used.
4. The benchmark runs every method on the same seeded puzzles.
