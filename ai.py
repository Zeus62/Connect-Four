import math
import random
from board import ROW_COUNT, COLUMN_COUNT, EMPTY, PLAYER_PIECE, AI_PIECE, WINDOW_LENGTH, get_valid_locations, get_next_open_row, drop_piece, winning_move

MAX_DEPTH = 5  # Limit minimax depth for performance

def evaluate_window(window, piece):
    """Heuristic function to score a window of four cells for the given piece."""
    score = 0
    opp = piece ^ 1
    if window.count(piece) == 4:
        score += 1000
    elif window.count(piece) == 3 and window.count(EMPTY) == 1:
        score += 50
    elif window.count(piece) == 2 and window.count(EMPTY) == 2:
        score += 5
    if window.count(opp) == 3 and window.count(EMPTY) == 1:
        score -= 10  # Penalize if opponent is close to winning
    return score

def state_value(board, piece):
    """Evaluate the board and return a score from the perspective of the given piece."""
    score = 0
    center_col = [board[r][3] for r in range(ROW_COUNT)]
    score += center_col.count(piece) * 10  # Favor center column
    for r in range(ROW_COUNT):
        row_arr = list(board[r, :])
        for c in range(COLUMN_COUNT - 3):
            score += evaluate_window(row_arr[c:c + WINDOW_LENGTH], piece)
    for c in range(COLUMN_COUNT):
        col_arr = list(board[:, c])
        for r in range(ROW_COUNT - 3):
            score += evaluate_window(col_arr[r:r + WINDOW_LENGTH], piece)
    for r in range(ROW_COUNT - 3):
        for c in range(COLUMN_COUNT - 3):
            diag1 = [board[r + i][c + i] for i in range(WINDOW_LENGTH)]
            diag2 = [board[r + 3 - i][c + i] for i in range(WINDOW_LENGTH)]
            score += evaluate_window(diag1, piece)
            score += evaluate_window(diag2, piece)
    return score

def is_terminal_node(board):
    """Check if the board is in a terminal state (win or draw)."""
    return (winning_move(board, PLAYER_PIECE) or
            winning_move(board, AI_PIECE) or
            len(get_valid_locations(board)) == 0)

def minimax(board, depth, alpha, beta, maximizingPlayer):
    """Minimax algorithm with alpha-beta pruning."""
    valid_cols = get_valid_locations(board)
    terminal = is_terminal_node(board)
    if depth == 0 or terminal:
        if terminal:
            if winning_move(board, AI_PIECE):
                return None, 1_000_000_000
            elif winning_move(board, PLAYER_PIECE):
                return None, -1_000_000_000
            else:
                return None, 0
        else:
            return None, state_value(board, AI_PIECE)
    if maximizingPlayer:
        value = -math.inf
        best_col = random.choice(valid_cols)
        for col in valid_cols:
            row = get_next_open_row(board, col)
            temp = board.copy()
            drop_piece(temp, row, col, AI_PIECE)
            _, new_score = minimax(temp, depth - 1, alpha, beta, False)
            if new_score > value:
                value = new_score
                best_col = col
            alpha = max(alpha, value)
            if alpha >= beta:
                break
        return best_col, value
    else:
        value = math.inf
        best_col = random.choice(valid_cols)
        for col in valid_cols:
            row = get_next_open_row(board, col)
            temp = board.copy()
            drop_piece(temp, row, col, PLAYER_PIECE)
            _, new_score = minimax(temp, depth - 1, alpha, beta, True)
            if new_score < value:
                value = new_score
                best_col = col
            beta = min(beta, value)
            if alpha >= beta:
                break
        return best_col, value
