"""Rule-based inference used for hints, with a human-readable explanation.

Rule 1 (naked single):  if a cell has exactly one candidate, it takes it.
Rule 2 (hidden single): if a digit fits only one cell of a unit, it goes there.
"""
from .board import UNITS, candidates

NAMES = ([f"row {n}" for n in range(1, 10)] + [f"column {n}" for n in range(1, 10)]
         + [f"box {n}" for n in range(1, 10)])


def cell_name(i):
    return f"R{i // 9 + 1}C{i % 9 + 1}"


def next_hint(grid):
    """Return (cell, value, explanation), or None if the rules cannot decide."""
    cand = {i: candidates(grid, i) for i in range(81) if grid[i] == 0}
    for i, values in cand.items():
        if len(values) == 1:
            return i, values[0], (f"Naked single: {values[0]} is the only value "
                                  f"left for {cell_name(i)}.")
    for name, unit in zip(NAMES, UNITS):
        for v in range(1, 10):
            spots = [i for i in unit if i in cand and v in cand[i]]
            if len(spots) == 1:
                return spots[0], v, (f"Hidden single: in {name}, {v} can only go "
                                     f"in {cell_name(spots[0])}.")
    return None


def apply_rules(grid):
    """Forward chaining: apply rules until no new fact can be derived."""
    g, steps = grid[:], []
    while (hint := next_hint(g)):
        i, v, why = hint
        g[i] = v
        steps.append(why)
    return g, steps
