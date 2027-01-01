import time

board = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9],
]

recursive_calls = 0   # Challenge 1
backtracks = 0        # Challenge 2


# Task 1: display the board
def print_board(board):
    for row in range(9):
        if row % 3 == 0 and row != 0:
            print("------+-------+------")
        for col in range(9):
            if col % 3 == 0 and col != 0:
                print("|", end=" ")
            print(board[row][col], end=" ")
        print()


# Task 2: find the first empty cell
def find_empty(board):
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                return row, col
    return None


# Task 3: validate a number (does not modify the board)
def is_valid(board, number, row, col):
    for c in range(9):
        if board[row][c] == number:
            return False

    for r in range(9):
        if board[r][col] == number:
            return False

    box_row = (row // 3) * 3
    box_col = (col // 3) * 3
    for r in range(box_row, box_row + 3):
        for c in range(box_col, box_col + 3):
            if board[r][c] == number:
                return False

    return True


# Challenge 6: pick the empty cell with the fewest candidates (MRV)
def find_best_cell(board):
    best_cell = None
    fewest = 10
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                count = sum(is_valid(board, n, row, col) for n in range(1, 10))
                if count < fewest:
                    best_cell, fewest = (row, col), count
    return best_cell


# Task 4: recursive solver with backtracking
def solve_sudoku(board):
    global recursive_calls, backtracks
    recursive_calls += 1

    empty = find_best_cell(board)   # use find_empty(board) for the basic version
    if empty is None:               # base case: puzzle solved
        return True

    row, col = empty
    for number in range(1, 10):
        if is_valid(board, number, row, col):
            board[row][col] = number
            if solve_sudoku(board):
                return True
            board[row][col] = 0     # backtrack
            backtracks += 1

    return False


# Challenge 5: find all solutions (capped, since some puzzles have millions)
def find_all_solutions(board, solutions, limit=100):
    empty = find_best_cell(board)
    if empty is None:
        solutions.append([row[:] for row in board])   # save a copy
        return

    row, col = empty
    for number in range(1, 10):
        if len(solutions) >= limit:
            return
        if is_valid(board, number, row, col):
            board[row][col] = number
            find_all_solutions(board, solutions, limit)
            board[row][col] = 0


# Check that the starting numbers don't break any rules
def is_legal_puzzle(board):
    for row in range(9):
        for col in range(9):
            number = board[row][col]
            if number != 0:
                board[row][col] = 0
                ok = is_valid(board, number, row, col)
                board[row][col] = number
                if not ok:
                    return False
    return True


# Challenge 4: user-defined puzzles
def get_user_board():
    print("Enter 9 rows of 9 digits (0 = empty), e.g. 530070000")
    new_board = []
    while len(new_board) < 9:
        text = input(f"Row {len(new_board) + 1}: ").replace(" ", "")
        if len(text) == 9 and all(ch in "0123456789" for ch in text):
            new_board.append([int(ch) for ch in text])
        else:
            print("Please enter exactly 9 digits.")
    return new_board


# Task 5: run the program
def main():
    puzzle = [row[:] for row in board]
    if input("Enter your own puzzle? (y/n): ").strip().lower() == "y":
        puzzle = get_user_board()

    print("\nOriginal puzzle:")
    print_board(puzzle)

    if not is_legal_puzzle(puzzle):
        print("\nNo solution: the starting numbers break Sudoku rules.")
        return

    original = [row[:] for row in puzzle]

    start = time.perf_counter()          # Challenge 3
    solved = solve_sudoku(puzzle)
    elapsed = time.perf_counter() - start

    if not solved:
        print("\nNo solution was found.")
        return

    print("\nSolved puzzle:")
    print_board(puzzle)
    print(f"\nRecursive calls: {recursive_calls}")
    print(f"Backtracks: {backtracks}")
    print(f"Time: {elapsed:.4f} seconds")

    solutions = []
    find_all_solutions(original, solutions)
    more = " or more" if len(solutions) == 100 else ""
    print(f"Number of solutions: {len(solutions)}{more}")


if __name__ == "__main__":
    main()