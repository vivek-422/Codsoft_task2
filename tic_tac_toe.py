import sys

# Board representation: 3x3 grid, ' ' = empty, 'X' = human, 'O' = AI
board = [' ' for _ in range(9)]

# Winning combinations (rows, columns, diagonals)
winning_combinations = [
    [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
    [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columns
    [0, 4, 8], [2, 4, 6]              # diagonals
]

def print_board():
    """Display the current board"""
    print("\n   |   |   ")
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("___|___|___")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("___|___|___")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print("   |   |   \n")

def is_winner(player):
    """Check if the given player has won"""
    for combo in winning_combinations:
        if all(board[i] == player for i in combo):
            return True
    return False

def is_draw():
    """Check if the game is a draw"""
    return ' ' not in board

def available_moves():
    """Return list of indices of empty cells"""
    return [i for i, cell in enumerate(board) if cell == ' ']

def make_move(position, player):
    """Place player's mark on the board"""
    board[position] = player

# === MINIMAX WITH ALPHA-BETA PRUNING ===
def minimax(alpha, beta, is_maximizing):
    """
    Returns best score for AI ('O') using Minimax with Alpha-Beta Pruning
    Scores: +10 (AI wins), -10 (Human wins), 0 (Draw)
    """
    if is_winner('O'):
        return 10
    if is_winner('X'):
        return -10
    if is_draw():
        return 0

    if is_maximizing:  # AI's turn (maximize)
        best_score = -sys.maxsize
        for move in available_moves():
            make_move(move, 'O')
            score = minimax(alpha, beta, False)
            board[move] = ' '  # undo move
            best_score = max(best_score, score)
            alpha = max(alpha, best_score)
            if beta <= alpha:
                break  # Alpha-beta cutoff
        return best_score
    else:  # Human's turn (minimize)
        best_score = sys.maxsize
        for move in available_moves():
            make_move(move, 'X')
            score = minimax(alpha, beta, True)
            board[move] = ' '  # undo move
            best_score = min(best_score, score)
            beta = min(beta, best_score)
            if beta <= alpha:
                break  # Alpha-beta cutoff
        return best_score

def ai_best_move():
    """Find the best move for AI using Minimax"""
    best_score = -sys.maxsize
    best_move = None
    for move in available_moves():
        make_move(move, 'O')
        score = minimax(-sys.maxsize, sys.maxsize, False)
        board[move] = ' '  # undo
        if score > best_score:
            best_score = score
            best_move = move
    return best_move

# === MAIN GAME LOOP ===
def play_tic_tac_toe():
    print("Welcome to Unbeatable Tic-Tac-Toe!")
    print("You are 'X', AI is 'O'. Enter position (0-8) as shown:")
    print(" 0 | 1 | 2 ")
    print(" 3 | 4 | 5 ")
    print(" 6 | 7 | 8 \n")

    print_board()

    while True:
        # Human move
        while True:
            try:
                move = int(input("Your move (0-8): "))
                if move < 0 or move > 8:
                    print("Invalid input. Choose a number between 0 and 8.")
                elif board[move] != ' ':
                    print("That spot is already taken!")
                else:
                    break
            except ValueError:
                print("Please enter a valid number (0-8).")

        make_move(move, 'X')
        print_board()

        if is_winner('X'):
            print("You win! Congratulations!")
            break
        if is_draw():
            print("It's a draw!")
            break

        # AI move
        print("AI is thinking...")
        ai_move = ai_best_move()
        make_move(ai_move, 'O')
        print(f"AI places 'O' at position {ai_move}")
        print_board()

        if is_winner('O'):
            print("AI wins! Better luck next time.")
            break
        if is_draw():
            print("It's a draw!")
            break

    print("Game Over. Thanks for playing!")

# === START THE GAME ===
if __name__ == "__main__":
    play_tic_tac_toe()
