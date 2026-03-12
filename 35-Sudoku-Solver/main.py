from board import load_board, print_board
from solver import solve

PUZZLE = "puzzles/puzzle1.txt"

board = load_board(PUZZLE)

print("\nOriginal Puzzle:\n")
print_board(board)

if solve(board):

    print("\nSolved Sudoku:\n")
    print_board(board)

else:
    print("No solution found")