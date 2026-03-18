board_size = 3


def print_board(board):
    print("_" * 4 * board_size)
    for x in range(board_size):
        print((" " * 3 + "|") * 3)
        print("", board[x * 3], "|", board[x * 3 + 1], "|", board[x * 3 + 2], "|")
        print(("_" * 3 + "|")*3)


def win_check(board, player):
    win = False
    win_combo = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6),
    ]
    for a, b, c in win_combo:
        if board[a] == board[b] == board[c] == player:
            win = True
    return win


def draw_game(board):
    return all(spot in ["X", "O"] for spot in board)


def game_step(board, player_symbol, player_name):
    while True:
        move = input(f"{player_name} ({player_symbol}) - choose a position (1-9): ").strip()
        if not move.isdigit():
            print("Please enter a number 1-9.")
            continue
        step = int(move) - 1
        if step < 0 or step > 8:
            print("Position must be 1-9.")
            continue
        if board[step] in ["X", "O"]:
            print("That spot is taken. Try another.")
            continue
        return step


def game():
    print("Welcome to Tic-Tac-Toe game!\n")

    board = [1, 2, 3, 4, 5, 6, 7, 8, 9]

    player_1 = input("Enter name for Player X: ").strip()
    if player_1 == "":
        player_1 = "Player X"

    player_2 = input("Enter name for Player O: ").strip()
    if player_2 == "":
        player_2 = "Player O"

    players = {"X": player_1, "O": player_2}
    turn = "X"

    while True:
        print_board(board)
        pos = game_step(board, turn, players[turn])
        board[pos] = turn

        win = win_check(board, turn)
        if win:
            print_board(board)
            print(f"Player {players[turn]} ({turn}) wins!")
            break

        if draw_game(board):
            print_board(board)
            print("It's a draw!")
            break

        turn = "O" if turn == "X" else "X"



if __name__ == "__main__":
  while True:
      game()
      restart = input("Do you want to play again? (y/n): ").strip()
      if restart != "y":
          break