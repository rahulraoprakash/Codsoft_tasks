def print_board(board):
    print()
    for i in range(3):
        print(" | ".join(board[i * 3:(i + 1) * 3]))
        if i < 2:
            print("--+---+--")
    print()


def check_winner(board):
    winning_combinations = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in winning_combinations:
        if board[a] == board[b] == board[c] and board[a] != " ":
            return board[a]

    if " " not in board:
        return "Draw"

    return None


def minimax(board, is_maximizing):
    result = check_winner(board)

    if result == "O":
        return 1
    if result == "X":
        return -1
    if result == "Draw":
        return 0

    if is_maximizing:
        best_score = -float("inf")

        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(board, False)
                board[i] = " "
                best_score = max(score, best_score)

        return best_score

    else:
        best_score = float("inf")

        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(board, True)
                board[i] = " "
                best_score = min(score, best_score)

        return best_score


def ai_move(board):
    best_score = -float("inf")
    best_move = None

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, False)
            board[i] = " "

            if score > best_score:
                best_score = score
                best_move = i

    return best_move


def play_game():
    board = [" "] * 9

    print("===== TIC TAC TOE AI =====")
    print("You are X | AI is O")
    print("Enter a position from 1 to 9.")

    print_board(["1", "2", "3", "4", "5",
                 "6", "7", "8", "9"])

    while True:
        try:
            move = int(input("Enter your move (1-9): ")) - 1

            if move < 0 or move > 8 or board[move] != " ":
                print("Invalid move! Try again.")
                continue

        except ValueError:
            print("Please enter a valid number.")
            continue

        board[move] = "X"
        print_board(board)

        result = check_winner(board)

        if result:
            break

        print("AI is thinking...")

        move = ai_move(board)
        board[move] = "O"

        print("AI selected position:", move + 1)
        print_board(board)

        result = check_winner(board)

        if result:
            break

    if result == "Draw":
        print("Game Draw!")
    else:
        print(result, "wins!")


play_game()
