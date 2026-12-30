import pytest

from puzzle.board import is_consistent, parse
from puzzle.generator import count_solutions, generate
from puzzle.logic import apply_rules, next_hint, remove_naked_pair
from puzzle.solvers import SOLVERS, solve


@pytest.mark.parametrize("method", SOLVERS)
def test_solver_returns_valid_solution(method):
    puzzle = generate("easy", 3)
    solution, stats = solve(puzzle, method)
    assert stats["status"] == "solved"
    assert 0 not in solution and is_consistent(solution)
    assert all(p in (0, s) for p, s in zip(puzzle, solution))


def test_rejects_bad_input():
    with pytest.raises(ValueError):
        parse("123")
    with pytest.raises(ValueError):
        parse("11" + "." * 79)


@pytest.mark.parametrize("method", SOLVERS)
def test_unsolvable_puzzle(method):
    # Legal clues, but cell 9 of row 1 has no possible value.
    grid = parse("12345678." + "........9" + "." * 63)
    solution, stats = solve(grid, method)
    assert solution is None and stats["status"] == "unsolvable"



def test_node_limit_is_reported():
    assert solve(generate("hard", 1), "naive", limit=5)[1]["status"] == "limit"


def test_generator_is_unique_and_reproducible():
    assert generate("medium", 7) == generate("medium", 7)
    assert count_solutions(generate("medium", 7)) == 1


def test_hint_matches_solution():
    puzzle = generate("easy", 2)
    solution, _ = solve(puzzle)
    i, v, why = next_hint(puzzle)
    assert solution[i] == v and why


def test_rules_never_contradict_solution():
    puzzle = generate("hard", 4)
    solution, _ = solve(puzzle)
    final, _ = apply_rules(puzzle)
    assert all(f in (0, s) for f, s in zip(final, solution))


def test_naked_pair_removes_candidates():
    cand = {0: [1, 2], 1: [1, 2], 2: [1, 2, 3]}
    assert remove_naked_pair(cand)
    assert cand[2] == [3]

def test_very_hard_samples_have_one_solution():
    with open("samples/very_hard.txt") as f:
        puzzles = [parse(line) for line in f if line.strip()]
    assert len(puzzles) == 3
    for puzzle in puzzles:
        assert count_solutions(puzzle) == 1