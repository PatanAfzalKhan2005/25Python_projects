def load_board(file):

    board = []

    with open(file) as f:
        for line in f:
            row = [int(x) for x in line.split()]
            board.append(row)

    return board


def print_board(board):

    for i in range(6):

        if i % 3 == 0 and i != 0:
            print("-"*21)

        for j in range(6):

            if j % 3 == 0 and j != 0:
                print("|", end=" ")

            print(board[i][j], end=" ")

        print()