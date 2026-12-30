"""Compare all solvers on the same seeded puzzles; writes results/."""
import csv
import platform
from statistics import mean, median

from puzzle.board import parse
from puzzle.generator import generate
from puzzle.logic import apply_rules
from puzzle.solvers import SOLVERS, solve

N, LIMIT = 20, 200_000


def main():
    sets = {lvl: [generate(lvl, s) for s in range(N)]
            for lvl in ("easy", "medium", "hard")}
    with open("samples/very_hard.txt") as f:
        sets["very_hard"] = [parse(line) for line in f if line.strip()]
    rows, summary = [], [
        f"Node limit {LIMIT}. Python {platform.python_version()}. "
        "Node counts of cpsat are solver branches, not comparable with the others.",
        "", "| set | method | solved | mean nodes | median ms |",
        "|---|---|---|---|---|"]
    for level, puzzles in sets.items():
        for method in SOLVERS:
            stats = []
            for n, p in enumerate(puzzles):
                sol, st = solve(p, method, LIMIT)
                stats.append(st)
                rows.append([level, n, method, st["status"], st["nodes"],
                             round(st["seconds"] * 1000, 3)])
            summary.append(
                f"| {level} | {method} | "
                f"{sum(s['status'] == 'solved' for s in stats)}/{len(stats)} | "
                f"{mean(s['nodes'] for s in stats):.0f} | "
                f"{median(s['seconds'] for s in stats) * 1000:.2f} |")
    summary += ["", "| set | solved by logic rules alone |", "|---|---|"]
    for level, puzzles in sets.items():
        done = sum(0 not in apply_rules(p)[0] for p in puzzles)
        summary.append(f"| {level} | {done}/{len(puzzles)} |")
    with open("results/raw.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["set", "puzzle", "method", "status", "nodes", "ms"])
        w.writerows(rows)
    with open("results/summary.md", "w") as f:
        f.write("\n".join(summary) + "\n")
    print("\n".join(summary))


if __name__ == "__main__":
    main()
