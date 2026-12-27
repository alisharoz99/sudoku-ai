# Guide for AI coding agents
Python Sudoku solver. `puzzle/` holds the logic, `main.py` the CLI, `tests/` pytest.
- A grid is a flat list of 81 ints, 0 = empty. Solvers must not modify their input.
- A new solver takes `(grid, limit)`, returns `(solution_or_None, nodes)`, raises
  `LimitReached`, and is registered in `SOLVERS`.
- Run `python -m pytest -q` after every change; rerun `benchmark.py` if solvers change.
- Never write results by hand or claim untested behaviour.
