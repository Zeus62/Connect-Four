import numpy as np


ROW_COUNT = 6
COLUMN_COUNT = 7
PLAYER = 0
AI = 1
EMPTY = 0
PLAYER_PIECE = 1
AI_PIECE = 2
WINDOW_LENGTH = 4
SQUARE_SIZE = 100  # Size of each square in the UI


def create_board():
    """Create a new game board as a 6x7 matrix filled with zeros."""
    return np.zeros((ROW_COUNT, COLUMN_COUNT))


def drop_piece(board, row, col, piece):
    """Place a piece on the board at the specified row and column."""
    board[row][col] = piece


def get_next_open_row(board, col):
    """Find the next available row in the given column."""
    for r in range(ROW_COUNT - 1, -1, -1):
        if board[r][col] == EMPTY:
            return r
    return -1


def is_valid_location(board, col):
    """Check if a move can be made in the specified column."""
    return get_next_open_row(board, col) != -1


def winning_move(board, piece):
    """Check if the given piece has a winning move on the board."""
    # Check horizontal locations
    for c in range(COLUMN_COUNT - 3):
        for r in range(ROW_COUNT):
            if all(board[r][c + i] == piece for i in range(WINDOW_LENGTH)):
                return True
    # Check vertical locations
    for c in range(COLUMN_COUNT):
        for r in range(ROW_COUNT - 3):
            if all(board[r + i][c] == piece for i in range(WINDOW_LENGTH)):
                return True
    # Check positively sloped diagonals
    for c in range(COLUMN_COUNT - 3):
        for r in range(ROW_COUNT - 3):
            if all(board[r + i][c + i] == piece for i in range(WINDOW_LENGTH)):
                return True
    # Check negatively sloped diagonals
    for c in range(COLUMN_COUNT - 3):
        for r in range(3, ROW_COUNT):
            if all(board[r - i][c + i] == piece for i in range(WINDOW_LENGTH)):
                return True
    return False


def get_valid_locations(board):
    """Return a list of columns where a move can be made."""
    return [c for c in range(COLUMN_COUNT) if is_valid_location(board, c)]
