def print_board(board):
    print("---------")
    board = [" " if cell == "_" else cell for cell in board]
    for start in range(0, 9, 3):
        print("|", *board[start:start + 3], "|")
    print("---------")


def game_result(board):
    lines = (
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6),
    )
    winners = set()
    for a, b, c in lines:
        if board[a] in ("X", "O") and board[a] == board[b] == board[c]:
            winners.add(board[a])

    if len(winners) > 1 or abs(board.count("X") - board.count("O")) > 1:
        return "Impossible"
    if "X" in winners:
        return "X wins"
    if "O" in winners:
        return "O wins"
    if "_" in board:
        return "Game not finished"
    return "Draw"


def make_move(board, player):
    while True:
        try:
            row, column = map(int, input("Enter the coordinates: ").split())
        except ValueError:
            print("You should enter numbers!")
            continue

        if not (1 <= row <= 3 and 1 <= column <= 3):
            print("Coordinates should be from 1 to 3!")
            continue

        index = (row - 1) * 3 + column - 1
        if board[index] != "_":
            print("This cell is occupied! Choose another one!")
            continue

        board[index] = player
        return


def main():
    board = ["_"] * 9
    player = "X"
    print_board(board)

    while True:
        make_move(board, player)
        print_board(board)
        result = game_result(board)
        if result != "Game not finished":
            print(result)
            break
        player = "O" if player == "X" else "X"


if __name__ == "__main__":
    try:
        main()
    except EOFError:
        pass
