"""Rule-based inference used for hints, with a human-readable explanation.

Rule 1 (naked single):  if a cell has exactly one candidate, it takes it.
Rule 2 (hidden single): if a digit fits only one cell of a unit, it goes there.
Rule 3 (naked pair):    two cells sharing the same two candidates remove them
                        from the rest of the unit.
"""
from .board import UNITS, candidates

NAMES = ([f"row {n}" for n in range(1, 10)] + [f"column {n}" for n in range(1, 10)]
         + [f"box {n}" for n in range(1, 10)])


def cell_name(i):
    return f"R{i // 9 + 1}C{i % 9 + 1}"


def find_single(cand):
    """Return (cell, value, explanation) for a naked or hidden single."""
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


def remove_naked_pair(cand):
    """Use one naked pair to remove candidates. Return the reason, or None."""
    for name, unit in zip(NAMES, UNITS):
        cells = [i for i in unit if i in cand]
        for a in cells:
            for b in cells:
                if a < b and len(cand[a]) == 2 and cand[a] == cand[b]:
                    pair = cand[a]
                    changed = False
                    for c in cells:
                        if c not in (a, b) and set(pair) & set(cand[c]):
                            cand[c] = [v for v in cand[c] if v not in pair]
                            changed = True
                    if changed:
                        return (f"Naked pair {pair} in {name} at "
                                f"{cell_name(a)} and {cell_name(b)}.")
    return None


def next_hint(grid):
    """Return (cell, value, explanation), or None if the rules cannot decide."""
    cand = {i: candidates(grid, i) for i in range(81) if grid[i] == 0}
    reasons = []
    while True:
        hint = find_single(cand)
        if hint:
            i, v, why = hint
            return i, v, " ".join(reasons + [why])
        reason = remove_naked_pair(cand)
        if reason is None:
            return None
        reasons.append(reason)


def apply_rules(grid):
    """Forward chaining: apply rules until no new fact can be derived."""
    g, steps = grid[:], []
    while (hint := next_hint(g)):
        i, v, why = hint
        g[i] = v
        steps.append(why)
    return g, steps