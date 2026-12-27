# Specification
- Input: text file of 81 cells (digits, `.` or `0` for empty).
- Output: solved grid with status, nodes and time; or a hint with its reason.
- Constraints: each row, column and box holds 1-9 once; search stops at a node limit.
- Acceptance tests: valid solution keeps the clues; bad input is rejected;
  unsolvable puzzle and node limit are reported; generated puzzle has one solution.
