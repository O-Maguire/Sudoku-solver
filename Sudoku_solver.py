import pandas as pd
import numpy as np
from openpyxl import load_workbook
from openpyxl.styles import Font
import os


def load_puzzle_from_excel(filename):
    """
    Loads the Sudoku grid from the specific Excel format shown.
    Assumes Row 1 has headers (A-I) and Column A has row numbers (1-9).
    Returns the grid and a mask of initial (given) values.
    """
    try:
        # header=0 uses the first row as column names
        # index_col=0 uses the first column as the index
        df = pd.read_excel(filename, header=0, index_col=0)

        # Convert the dataframe to a 9x9 list of lists (numpy array)
        # fillna(0) replaces empty Excel cells with 0
        grid = df.fillna(0).astype(int).values.tolist()

        # Create a mask to track which cells were initially filled (True = initial value)
        initial_mask = [[grid[i][j] != 0 for j in range(9)] for i in range(9)]

        print(f"Successfully loaded puzzle from {filename}")
        return grid, initial_mask
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        return None, None
    except Exception as e:
        print(f"Error loading file: {e}")
        return None, None


def print_grid(grid):
    """Prints the grid in a readable format."""
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print("- - - - - - - - - - - -")

        line = ""
        for j in range(9):
            if j % 3 == 0 and j != 0:
                line += " | "

            val = grid[i][j]
            line += str(val) if val != 0 else "."
            line += " "
        print(line)
    print("\n")


def find_empty(grid):
    """Finds an empty cell (represented by 0)."""
    for r in range(9):
        for c in range(9):
            if grid[r][c] == 0:
                return (r, c)  # row, col
    return None


def is_valid(grid, num, pos):
    """Checks if placing 'num' at 'pos' (row, col) is valid."""
    row, col = pos

    # Check Row
    for i in range(9):
        if grid[row][i] == num and col != i:
            return False

    # Check Column
    for i in range(9):
        if grid[i][col] == num and row != i:
            return False

    # Check 3x3 Box
    box_x = col // 3
    box_y = row // 3

    for i in range(box_y * 3, box_y * 3 + 3):
        for j in range(box_x * 3, box_x * 3 + 3):
            if grid[i][j] == num and (i, j) != pos:
                return False

    return True


def solve(grid):
    """Solves the Sudoku grid using backtracking."""
    find = find_empty(grid)
    if not find:
        return True  # Puzzle solved
    else:
        row, col = find

    for i in range(1, 10):
        if is_valid(grid, i, (row, col)):
            grid[row][col] = i

            if solve(grid):
                return True

            grid[row][col] = 0  # Backtrack

    return False


def save_solution_to_excel(grid, initial_mask, output_filename):
    """
    Saves the solved grid back to an Excel file matching the original format.
    Makes initial (given) values bold.
    """
    # Create column headers A-I
    columns = [chr(65 + i) for i in range(9)]
    # Create row index 1-9
    index = [i + 1 for i in range(9)]

    df = pd.DataFrame(grid, index=index, columns=columns)

    # Save to Excel
    df.to_excel(output_filename)

    # Now apply bold formatting to initial values
    wb = load_workbook(output_filename)
    ws = wb.active

    bold_font = Font(bold=True)

    # Apply bold to cells that were initially filled
    # Note: Excel cell references are 1-indexed and we have headers
    # Row 1 is headers, Column A is index
    # So data starts at B2
    for i in range(9):
        for j in range(9):
            if initial_mask[i][j]:
                # Excel row = i + 2 (skip header row)
                # Excel col = j + 2 (skip index column)
                cell = ws.cell(row=i + 2, column=j + 2)
                cell.font = bold_font

    wb.save(output_filename)
    print(f"Solution saved to {output_filename}")


def get_output_filename(input_filename):
    """
    Generates output filename by appending '_solved' before the extension.
    Example: 'puzzle.xlsx' -> 'puzzle_solved.xlsx'
    """
    base_name, extension = os.path.splitext(input_filename)
    return f"{base_name}_solved{extension}"


# --- MAIN EXECUTION ---
if __name__ == "__main__":
    # 1. Define your input file name here
    input_file = "Example_Sudoku_test.xlsx"

    # Load the puzzle
    puzzle_grid, initial_mask = load_puzzle_from_excel(input_file)

    if puzzle_grid:
        print("Original Puzzle:")
        print_grid(puzzle_grid)

        # Solve the puzzle
        if solve(puzzle_grid):
            print("Solved Puzzle:")
            print_grid(puzzle_grid)

            # Generate output filename automatically
            output_file = get_output_filename(input_file)

            # Save result with bold formatting for initial values
            save_solution_to_excel(puzzle_grid, initial_mask, output_file)
        else:
            print("No solution exists for this puzzle.")