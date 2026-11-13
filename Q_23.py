def practical_23():
    """Human (X) vs computer (O) Tic-Tac-Toe using Minimax."""
    board = [" "] * 9
    wins = [(0,1,2), (3,4,5), (6,7,8), (0,3,6),
            (1,4,7), (2,5,8), (0,4,8), (2,4,6)]

    def winner():
        for a, b, c in wins:
            if board[a] == board[b] == board[c] != " ":
                return board[a]
        return None

    def display():
        for i in range(0, 9, 3):
            print(" | ".join(board[i:i+3]))
            if i < 6:
                print("--+---+--")

    def minimax(is_maximizing):
        result = winner()
        if result == "O":
            return 1
        if result == "X":
            return -1
        if " " not in board:
            return 0

        if is_maximizing:
            best = -float("inf")
            for i in range(9):
                if board[i] == " ":
                    board[i] = "O"
                    best = max(best, minimax(False))
                    board[i] = " "
            return best
        else:
            best = float("inf")
            for i in range(9):
                if board[i] == " ":
                    board[i] = "X"
                    best = min(best, minimax(True))
                    board[i] = " "
            return best

    while True:
        display()
        try:
            move = int(input("Choose a position (1-9): ")) - 1
        except ValueError:
            print("Enter a number from 1 to 9.")
            continue
        if move not in range(9) or board[move] != " ":
            print("Invalid or occupied position.")
            continue

        board[move] = "X"
        if winner() == "X":
            display()
            print("You win!")
            break
        if " " not in board:
            display()
            print("Draw!")
            break

        best_score = -float("inf")
        best_move = None
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(False)
                board[i] = " "
                if score > best_score:
                    best_score, best_move = score, i
        board[best_move] = "O"

        if winner() == "O":
            display()
            print("Computer wins!")
            break
        if " " not in board:
            display()
            print("Draw!")
            break
practical_23()