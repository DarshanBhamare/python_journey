# ✨ Added Sudoku Solver in Python
# 🧩 Description

# A clean and efficient Sudoku Solver implemented using backtracking.

# Solves any 9x9 Sudoku puzzle.

# Includes clear code structure and helpful comments.

# Prints the Sudoku before and after solving.

# 🚀 Highlights

# Simple, modular, and beginner-friendly.

# Uses recursion and validation checks for each move.

# Great example of backtracking in action!


from typing import List, Tuple, Optional

# Type alias for better readability
Grid = List[List[int]]


def print_grid(board: Grid) -> None:
    """Pretty-print the Sudoku grid."""
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print("-" * 21)
        for j in range(9):
            if j % 3 == 0 and j != 0:
                print("|", end=" ")
            print(board[i][j] if board[i][j] != 0 else ".", end=" ")
        print()
    print()


def find_empty(board: Grid) -> Optional[Tuple[int, int]]:
    """Finds an empty cell (represented by 0). Returns (row, col) or None."""
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                return i, j
    return None


def is_valid(board: Grid, num: int, pos: Tuple[int, int]) -> bool:
    """Checks if placing `num` at position `pos` is valid according to Sudoku rules."""
    row, col = pos

    # Row check
    if num in board[row]:
        return False

    # Column check
    if num in [board[i][col] for i in range(9)]:
        return False

    # Subgrid check
    box_x, box_y = col // 3, row // 3
    for i in range(box_y * 3, box_y * 3 + 3):
        for j in range(box_x * 3, box_x * 3 + 3):
            if board[i][j] == num:
                return False

    return True


def solve_sudoku(board: Grid) -> bool:
    """Solves the Sudoku puzzle using backtracking."""
    empty_pos = find_empty(board)
    if not empty_pos:
        return True  # Solved

    row, col = empty_pos

    for num in range(1, 10):
        if is_valid(board, num, (row, col)):
            board[row][col] = num

            if solve_sudoku(board):
                return True

            board[row][col] = 0  # Backtrack

    return False


def main() -> None:
    """Example Sudoku puzzle to demonstrate functionality."""
    sudoku_board = [
        [7, 8, 0, 4, 0, 0, 1, 2, 0],
        [6, 0, 0, 0, 7, 5, 0, 0, 9],
        [0, 0, 0, 6, 0, 1, 0, 7, 8],
        [0, 0, 7, 0, 4, 0, 2, 6, 0],
        [0, 0, 1, 0, 5, 0, 9, 3, 0],
        [9, 0, 4, 0, 6, 0, 0, 0, 5],
        [0, 7, 0, 3, 0, 0, 0, 1, 2],
        [1, 2, 0, 0, 0, 7, 4, 0, 0],
        [0, 4, 9, 2, 0, 6, 0, 0, 7],
    ]

    print("🧩 Original Sudoku:\n")
    print_grid(sudoku_board)

    if solve_sudoku(sudoku_board):
        print("✅ Solved Sudoku:\n")
        print_grid(sudoku_board)
    else:
        print("❌ No solution exists.")


if __name__ == "__main__":
    main()
