def find_empty(board):

    size = len(board)

    for i in range(size):
        for j in range(size):

            if board[i][j] == 0:
                return i, j

    return None


def valid(board, num, pos):

    size = len(board)
    row, col = pos

    # row check
    for j in range(size):
        if board[row][j] == num and j != col:
            return False

    # column check
    for i in range(size):
        if board[i][col] == num and i != row:
            return False

    # box size for 6x6 sudoku (2x3)
    box_x = col // 3
    box_y = row // 2

    for i in range(box_y*2, box_y*2+2):
        for j in range(box_x*3, box_x*3+3):

            if board[i][j] == num and (i,j) != pos:
                return False

    return True


def solve(board):

    size = len(board)

    find = find_empty(board)

    if not find:
        return True

    row, col = find

    for num in range(1, size+1):

        if valid(board, num, (row,col)):

            board[row][col] = num

            if solve(board):
                return True

            board[row][col] = 0

    return False