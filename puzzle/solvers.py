"""Search strategies. Each returns (solution or None, stats)."""
import heapq
import time
from itertools import count

from .board import PEERS, candidates, is_consistent


class LimitReached(Exception):
    pass


def naive_backtracking(grid, limit):
    """BASELINE (uninformed DFS): first empty cell, values 1..9."""
    g, nodes = grid[:], 0

    def dfs():
        nonlocal nodes
        if 0 not in g:
            return True
        i = g.index(0)
        for v in candidates(g, i):
            nodes += 1
            if nodes > limit:
                raise LimitReached
            g[i] = v
            if dfs():
                return True
            g[i] = 0
        return False

    return (g if dfs() else None), nodes


def csp_backtracking(grid, limit):
    """CSP: MRV variable ordering plus forward checking on domains."""
    g, nodes = grid[:], 0
    domains = {i: set(candidates(g, i)) for i in range(81) if g[i] == 0}

    def dfs():
        nonlocal nodes
        if not domains:
            return True
        i = min(domains, key=lambda c: len(domains[c]))  # MRV
        values = domains.pop(i)
        for v in sorted(values):
            nodes += 1
            if nodes > limit:
                raise LimitReached
            pruned = [j for j in PEERS[i] if j in domains and v in domains[j]]
            for j in pruned:
                domains[j].remove(v)
            g[i] = v
            if all(domains[j] for j in pruned) and dfs():  # forward check
                return True
            g[i] = 0
            for j in pruned:
                domains[j].add(v)
        domains[i] = values
        return False

    if any(not d for d in domains.values()):
        return None, 0
    return (g if dfs() else None), nodes


def heuristic(grid):
    """Lower is better: remaining choices over all empty cells.
    Returns None for a dead end (some cell has no choice)."""
    total = 0
    for i in range(81):
        if grid[i] == 0:
            n = len(candidates(grid, i))
            if n == 0:
                return None
            total += n
    return total


def best_first(grid, limit):
    """Informed search: greedy best-first over partial grids."""
    nodes, tie = 0, count()
    start = heuristic(grid)
    frontier = [] if start is None else [(start, next(tie), grid[:])]
    while frontier:
        _, _, g = heapq.heappop(frontier)
        if 0 not in g:
            return g, nodes
        # Branch on the most constrained cell only, to keep the tree small.
        i = min((c for c in range(81) if g[c] == 0),
                key=lambda c: len(candidates(g, c)))
        for v in candidates(g, i):
            nodes += 1
            if nodes > limit:
                raise LimitReached
            child = g[:]
            child[i] = v
            h = heuristic(child)
            if h is not None:
                heapq.heappush(frontier, (h, next(tie), child))
    return None, nodes


def cp_sat(grid, limit):
    """Independent exploration: Google OR-Tools CP-SAT solver."""
    from ortools.sat.python import cp_model

    from .board import UNITS

    model = cp_model.CpModel()
    cells = [model.new_int_var(1, 9, f"c{i}") for i in range(81)]
    for unit in UNITS:
        model.add_all_different([cells[i] for i in unit])
    for i, v in enumerate(grid):
        if v:
            model.add(cells[i] == v)
    solver = cp_model.CpSolver()
    solver.parameters.num_workers = 1
    status = solver.solve(model)
    if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return None, solver.num_branches
    return [solver.value(c) for c in cells], solver.num_branches


SOLVERS = {"naive": naive_backtracking, "csp": csp_backtracking,
           "bestfirst": best_first, "cpsat": cp_sat}


def solve(grid, method="csp", limit=200_000):
    if method == "cpsat":
        import ortools.sat.python.cp_model  # noqa: F401  (keep import out of timing)
    start = time.perf_counter()
    status = "solved"
    if not is_consistent(grid):
        solution, nodes = None, 0
    else:
        try:
            solution, nodes = SOLVERS[method](grid, limit)
        except LimitReached:
            solution, nodes, status = None, limit, "limit"
    if solution is None and status != "limit":
        status = "unsolvable"
    return solution, {"status": status, "nodes": nodes,
                      "seconds": time.perf_counter() - start}
