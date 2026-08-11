import math

# Display the board
def print_board(board):
    print("\n")
    for i in range(3):
        print(" | ".join(board[i]))
        if i < 2:
            print("--+---+--")
    print()

# Check for winner
def check_winner(board):
    # Rows
    for row in board:
        if row[0] == row[1] == row[2] != " ":
            return row[0]

    # Columns
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] != " ":
            return board[0][col]

    # Diagonals
    if board[0][0] == board[1][1] == board[2][2] != " ":
        return board[0][0]

    if board[0][2] == board[1][1] == board[2][0] != " ":
        return board[0][2]

    return None

# Check if board is full
def is_full(board):
    for row in board:
        if " " in row:
            return False
    return True

# Minimax Algorithm
def minimax(board, depth, is_max):
    winner = check_winner(board)

    if winner == "O":
        return 10 - depth
    elif winner == "X":
        return depth - 10
    elif is_full(board):
        return 0

    if is_max:
        best = -math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == " ":
                    board[i][j] = "O"
                    score = minimax(board, depth + 1, False)
                    board[i][j] = " "
                    best = max(best, score)
        return best
    else:
        best = math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == " ":
                    board[i][j] = "X"
                    score = minimax(board, depth + 1, True)
                    board[i][j] = " "
                    best = min(best, score)
        return best

# AI Move
def ai_move(board):
    best_score = -math.inf
    move = (-1, -1)

    for i in range(3):
        for j in range(3):
            if board[i][j] == " ":
                board[i][j] = "O"
                score = minimax(board, 0, False)
                board[i][j] = " "

                if score > best_score:
                    best_score = score
                    move = (i, j)

    board[move[0]][move[1]] = "O"

# Human Move
def human_move(board):
    while True:
        try:
            row = int(input("Enter row (0-2): "))
            col = int(input("Enter column (0-2): "))

            if 0 <= row <= 2 and 0 <= col <= 2:
                if board[row][col] == " ":
                    board[row][col] = "X"
                    break
                else:
                    print("Cell already occupied!")
            else:
                print("Enter values between 0 and 2.")
        except ValueError:
            print("Invalid input!")

# Main Game
board = [[" " for _ in range(3)] for _ in range(3)]

print("=== Tic-Tac-Toe AI ===")
print("You are X")
print("AI is O")

while True:
    print_board(board)

    # Human Turn
    human_move(board)

    if check_winner(board) == "X":
        print_board(board)
        print("🎉 You Win!")
        break

    if is_full(board):
        print_board(board)
        print("It's a Draw!")
        break

    # AI Turn
    ai_move(board)

    if check_winner(board) == "O":
        print_board(board)
        print("🤖 AI Wins!")
        break

    if is_full(board):
        print_board(board)
        print("It's a Draw!")
        break