"""Command-line interface. Run `python main.py -h`."""
import argparse
import sys

from puzzle.board import parse, show
from puzzle.generator import CLUES, generate
from puzzle.logic import apply_rules, cell_name, next_hint
from puzzle.solvers import SOLVERS, solve


def main():
    ap = argparse.ArgumentParser(description="Intelligent Sudoku solver suite")
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("solve", "hint", "explain"):
        p = sub.add_parser(name)
        p.add_argument("file", help="text file with 81 characters")
        if name == "solve":
            p.add_argument("--method", choices=SOLVERS, default="csp")
    p = sub.add_parser("generate")
    p.add_argument("level", choices=CLUES)
    p.add_argument("--seed", type=int, default=1)
    args = ap.parse_args()

    if args.cmd == "generate":
        print("".join(str(v) if v else "." for v in generate(args.level, args.seed)))
        return
    try:
        with open(args.file) as f:
            grid = parse(f.read())
    except (OSError, ValueError) as e:
        sys.exit(f"Error: {e}")
    print(show(grid), "\n")

    if args.cmd == "solve":
        solution, stats = solve(grid, args.method)
        print(show(solution) if solution else "No solution returned.")
        print(f"\nstatus={stats['status']} nodes={stats['nodes']} "
              f"time={stats['seconds']:.4f}s")
    elif args.cmd == "hint":
        hint = next_hint(grid)
        if hint:
            i, v, why = hint
            print(f"Hint: put {v} at {cell_name(i)}. {why}")
        else:
            print("No hint from the current rules. Use 'solve'.")
    else:
        final, steps = apply_rules(grid)
        print("\n".join(steps) or "No rule applies.")
        print("\n" + show(final))
        print("\nSolved by logic alone." if 0 not in final
              else "\nRules are stuck; search is needed.")


if __name__ == "__main__":
    main()
