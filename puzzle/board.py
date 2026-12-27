"""Sudoku board model. A grid is a list of 81 ints; 0 means empty."""

ROWS = [[r * 9 + c for c in range(9)] for r in range(9)]
COLS = [[r * 9 + c for r in range(9)] for c in range(9)]
BOXES = [[(br + r) * 9 + bc + c for r in range(3) for c in range(3)]
         for br in (0, 3, 6) for bc in (0, 3, 6)]
UNITS = ROWS + COLS + BOXES
# Peers of a cell: every other cell that must hold a different value.
PEERS = [sorted({j for u in UNITS if i in u for j in u} - {i}) for i in range(81)]


def parse(text):
    """Read 81 cells; '.' or '0' is empty, whitespace is ignored."""
    chars = "".join(text.split())
    if len(chars) != 81 or any(ch not in ".0123456789" for ch in chars):
        raise ValueError("Puzzle must have exactly 81 characters: digits or '.'")
    grid = [0 if ch == "." else int(ch) for ch in chars]
    if not is_consistent(grid):
        raise ValueError("Puzzle breaks Sudoku rules (duplicate in a row, column or box)")
    return grid


def is_consistent(grid):
    return all(grid[i] == 0 or all(grid[j] != grid[i] for j in PEERS[i])
               for i in range(81))


def candidates(grid, i):
    """Values the empty cell i can still take."""
    used = {grid[j] for j in PEERS[i]}
    return [v for v in range(1, 10) if v not in used]


def show(grid):
    lines = []
    for r in range(9):
        if r in (3, 6):
            lines.append("------+-------+------")
        v = [str(x) if x else "." for x in grid[r * 9:r * 9 + 9]]
        lines.append(" | ".join(" ".join(v[c:c + 3]) for c in (0, 3, 6)))
    return "\n".join(lines)
