"""Seeded puzzle generator. Every puzzle has exactly one solution."""
import random

from .board import candidates

CLUES = {"easy": 45, "medium": 34, "hard": 26}


def _fill(g, rng, limit, found):
    """Count solutions up to `limit`; the last one found is kept in `found`."""
    empty = [i for i in range(81) if g[i] == 0]
    if not empty:
        found.append(g[:])
        return 1
    i = min(empty, key=lambda c: len(candidates(g, c)))
    values = candidates(g, i)
    rng.shuffle(values)
    total = 0
    for v in values:
        g[i] = v
        total += _fill(g, rng, limit - total, found)
        g[i] = 0
        if total >= limit:
            break
    return total


def count_solutions(grid, limit=2):
    return _fill(grid[:], random.Random(0), limit, [])


def generate(level, seed):
    """Remove clues while the solution stays unique. The clue target is a goal:
    a hard puzzle may keep a few more clues than 26."""
    rng = random.Random(seed)
    found = []
    _fill([0] * 81, rng, 1, found)
    g = found[0]
    cells = list(range(81))
    rng.shuffle(cells)
    for i in cells:
        if sum(v != 0 for v in g) <= CLUES[level]:
            break
        old, g[i] = g[i], 0
        if count_solutions(g) != 1:
            g[i] = old
    return g
