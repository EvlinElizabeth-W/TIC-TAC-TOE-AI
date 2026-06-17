import math
import sys

# Constants for pieces
X_PIECE = 'X'
O_PIECE = 'O'
EMPTY = ' '


def print_board(board):
    """Renders the current game board in the console."""
    print("\n")
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---|---|---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---|---|---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print("\n")


def is_moves_left(board):
    """Returns True if there are empty cells left on the board."""
    return EMPTY in board


def evaluate(board, ai_piece, human_piece):
    """Scores the board. +10 for AI win, -10 for Human win, 0 otherwise."""
    # Checking Rows for victory.
    for row in range(0, 9, 3):
        if board[row] == board[row + 1] == board[row + 2] and board[row] != EMPTY:
            return 10 if board[row] == ai_piece else -10

    # Checking Columns for victory.
    for col in range(3):
        if board[col] == board[col + 3] == board[col + 6] and board[col] != EMPTY:
            return 10 if board[col] == ai_piece else -10

    # Checking Diagonals for victory.
    if board[0] == board[4] == board[8] and board[0] != EMPTY:
        return 10 if board[0] == ai_piece else -10

    if board[2] == board[4] == board[6] and board[2] != EMPTY:
        return 10 if board[2] == ai_piece else -10

    return 0


def minimax(board, depth, is_max, ai_piece, human_piece):
    """The Minimax algorithm recursive function."""
    score = evaluate(board, ai_piece, human_piece)

    if score == 10 or score == -10:
        return score

    if not is_moves_left(board):
        return 0

    if is_max:
        best = -math.inf
        for i in range(9):
            if board[i] == EMPTY:
                board[i] = ai_piece
                best = max(best, minimax(board, depth + 1, False, ai_piece, human_piece))
                board[i] = EMPTY
        return best
    else:
        best = math.inf
        for i in range(9):
            if board[i] == EMPTY:
                board[i] = human_piece
                best = min(best, minimax(board, depth + 1, True, ai_piece, human_piece))
                board[i] = EMPTY
        return best


def find_best_move(board, ai_piece, human_piece):
    """Evaluates all available moves using minimax and returns the best choice."""
    best_val = -math.inf
    best_move = -1

    for i in range(9):
        if board[i] == EMPTY:
            board[i] = ai_piece
            move_val = minimax(board, 0, False, ai_piece, human_piece)
            board[i] = EMPTY

            if move_val > best_val:
                best_move = i
                best_val = move_val

    return best_move


def play_game():
    board = [EMPTY] * 9

    print("==============================================")
    print("🤖 Unbeatable AI Tic-Tac-Toe 🤖")
    print("==============================================")

    # User choice for side selection
    human_piece = ''
    while human_piece not in [X_PIECE, O_PIECE]:
        try:
            choice = input("Choose your side (X or O): ").strip().upper()
            if choice in [X_PIECE, O_PIECE]:
                human_piece = choice
            else:
                print("Invalid input. Please type 'X' or 'O'.")
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            sys.exit()

    ai_piece = O_PIECE if human_piece == X_PIECE else X_PIECE

    print(f"\n✨ Game started! You are '{human_piece}', AI is '{ai_piece}'.")
    print("Positions are numbered 1 to 9 as shown below:")
    print_board(['1', '2', '3', '4', '5', '6', '7', '8', '9'])

    # Determine who goes first (X always goes first)
    current_turn = X_PIECE

    # Game loop
    while is_moves_left(board) and evaluate(board, ai_piece, human_piece) == 0:
        if current_turn == human_piece:
            # Human Turn
            while True:
                try:
                    move = int(input(f"Your turn ({human_piece}). Enter move (1-9): ")) - 1
                    if 0 <= move <= 8 and board[move] == EMPTY:
                        board[move] = human_piece
                        break
                    else:
                        print("Invalid move. Spot is taken or out of range.")
                except (ValueError, IndexError):
                    print("Please enter a valid number between 1 and 9.")
                except (KeyboardInterrupt, EOFError):
                    print("\nGoodbye!")
                    sys.exit()

            print_board(board)
            current_turn = ai_piece
        else:
            # AI Turn
            print(f"🤖 AI ({ai_piece}) is thinking...")
            ai_move = find_best_move(board, ai_piece, human_piece)
            board[ai_move] = ai_piece
            print_board(board)
            current_turn = human_piece

    # Determine game outcome
    final_score = evaluate(board, ai_piece, human_piece)
    if final_score == 10:
        print("🤖 AI Wins! Better luck next time.")
    elif final_score == -10:
        print("🎉 Incredible! You won!")
    else:
        print("🤝 It's a draw! Well played.")


# Main program block handling restarts
if __name__ == "__main__":
    while True:
        play_game()

        # Replay prompt loop
        play_again = ""
        while play_again not in ['Y', 'N']:
            try:
                play_again = input("\n🔄 Do you want to play again? (Y/N): ").strip().upper()
                if play_again not in ['Y', 'N']:
                    print("Please enter 'Y' for Yes or 'N' for No.")
            except (KeyboardInterrupt, EOFError):
                print("\nGoodbye!")
                sys.exit()

        if play_again == 'N':
            print("\nThanks for playing! Final goodbye from the AI. 👋")
            break
