# 🧩 Excel Sudoku Solver

A Python-based Sudoku solver that reads puzzles from Excel files, solves them using a backtracking algorithm, and writes the solution back to a formatted Excel file — with original (given) values displayed in **bold**.

---

## Features

- Reads Sudoku puzzles from `.xlsx` files
- Solves puzzles using recursive backtracking
- Writes the solution back to a new Excel file
- Preserves original given values in **bold** for easy identification
- Auto-generates output filename (e.g. `puzzle.xlsx` → `puzzle_solved.xlsx`)

---

## Requirements

- Python 3.7+
- [pandas](https://pandas.pydata.org/)
- [openpyxl](https://openpyxl.readthedocs.io/)
- [numpy](https://numpy.org/)

Install dependencies:

```bash
pip install pandas openpyxl numpy
```

---

## Excel File Format

The input `.xlsx` file must follow this structure:

- **Row 1**: Column headers `A` through `I`
- **Column A**: Row numbers `1` through `9`
- Empty cells represent blank squares
- Pre-filled cells contain integers 1–9

Example:

|   | A | B | C | D | E | F | G | H | I |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5 | 3 |   |   | 7 |   |   |   |   |
| 2 | 6 |   |   | 1 | 9 | 5 |   |   |   |
| 3 |   | 9 | 8 |   |   |   |   | 6 |   |
| ... | | | | | | | | | |

---

## Usage

1. Place your puzzle `.xlsx` file in the project directory.
2. Edit the `input_file` variable in the script to match your filename:

```python
input_file = "your_puzzle.xlsx"
```

3. Run the script:

```bash
python sudoku_solver.py
```

4. The solved puzzle will be saved as `your_puzzle_solved.xlsx` in the same directory.

---

## How It Works

The solver uses a **backtracking algorithm**:

1. Find the next empty cell (value = 0)
2. Try placing digits 1–9
3. For each digit, check it doesn't violate Sudoku rules (no duplicates in the same row, column, or 3×3 box)
4. If valid, place the digit and recurse to the next empty cell
5. If no digit works, backtrack and try the next option in the previous cell
6. Repeat until the grid is fully solved

---

## Project Structure

```
.
├── sudoku_solver.py       # Main script
├── your_puzzle.xlsx       # Input puzzle (user-provided)
├── your_puzzle_solved.xlsx  # Output solution (auto-generated)
└── README.md
```

---

## Limitations

- Input file must exactly follow the expected Excel format (headers A–I, index 1–9)
- Only solves puzzles with a valid unique solution
- Does not currently validate whether the input puzzle itself is legal

---

## Potential Improvements

- **MRV heuristic**: Pick the cell with the fewest remaining options first to reduce backtracking
- **Constraint propagation**: Eliminate candidates proactively (à la Peter Norvig's solver)
- **Dancing Links (DLX)**: Reframe as an exact cover problem for maximum speed
- **GUI**: Drag-and-drop interface for puzzle input
- **Batch mode**: Solve multiple puzzles from a folder at once
