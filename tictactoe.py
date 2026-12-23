"""Tic Tac Toe: a two-player game for the terminal."""

# Every set of three positions that wins the game.
# The board is a list of 9 items, so positions are 0 to 8.
WINNING_LINES = [
    [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
    [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columns
    [0, 4, 8], [2, 4, 6],             # diagonals
]


def create_board():
    """Return a new board, with each square showing its number."""
    return ["1", "2", "3", "4", "5", "6", "7", "8", "9"]


def print_board(board):
    """Display the board as a 3x3 grid."""
    print()
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print()


def get_move(board, player):
    """Keep asking until the player picks a free square. Return its index."""
    while True:
        choice = input(f"Player {player}, choose a square (1-9): ").strip()

        if choice not in create_board():
            print("Please enter a number from 1 to 9.")
            continue

        index = int(choice) - 1  # squares start at 1, lists start at 0

        if board[index] in ["X", "O"]:
            print("That square is already taken. Try another one.")
            continue

        return index


def is_winner(board, player):
    """Return True if the player has three in a row."""
    for a, b, c in WINNING_LINES:
        if board[a] == player and board[b] == player and board[c] == player:
            return True
    return False


def is_full(board):
    """Return True if there are no free squares left."""
    for square in board:
        if square not in ["X", "O"]:
            return False
    return True


def play_game():
    """Play one game from start to finish."""
    board = create_board()
    player = "X"

    while True:
        print_board(board)
        move = get_move(board, player)
        board[move] = player

        if is_winner(board, player):
            print_board(board)
            print(f"Player {player} wins!")
            return

        if is_full(board):
            print_board(board)
            print("It's a tie!")
            return

        # Switch to the other player
        if player == "X":
            player = "O"
        else:
            player = "X"


def main():
    print("Welcome to Tic Tac Toe!")

    while True:
        play_game()
        again = input("Play again? (y/n): ").strip().lower()
        if again not in ["y", "yes"]:
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()