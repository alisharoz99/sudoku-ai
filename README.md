# Intelligent Sudoku Solver Suite (CCP option C02)

## Problem
Solve Sudoku puzzles, give explainable hints, and compare search methods on
increasingly difficult inputs against naive backtracking.

## Features
Solve with four methods, explainable hints, rule-by-rule explanation, seeded
puzzle generator, input validation, node limit, benchmark.

## Setup (Python 3.10+)
    python -m venv .venv
    source .venv/bin/activate      # Windows: .venv\Scripts\activate
    pip install -r requirements.txt

## Run
    python main.py solve samples/hard.txt --method csp   # naive | csp | bestfirst | cpsat
    python main.py hint samples/easy.txt
    python main.py explain samples/medium.txt
    python main.py generate hard --seed 5
    python -m pytest -q
    python benchmark.py

## Course concept mapping
| Topic | Where | Evidence |
|---|---|---|
| Constraint satisfaction | `puzzle/solvers.py` `csp_backtracking` (domains, MRV, forward checking) | tests, `results/summary.md` |
| Uninformed and informed search | `naive_backtracking` (DFS), `best_first` (heuristic) | node counts in `results/summary.md` |
| Logic and knowledge representation | `puzzle/logic.py` (rules, forward chaining, explanations) | `test_rules_never_contradict_solution` |

## Beyond the classroom
- **OR-Tools CP-SAT** (`cp_sat`): solves every benchmark puzzle, but has startup
  overhead on easy ones and gives no human-readable reasoning.
- **pytest** (`tests/`): automated checks. It only tests the cases we wrote.

## Results
See `results/summary.md` (timings differ between machines).
