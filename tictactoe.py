"""
Tic Tac Toe Player
"""
import copy
import math

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    count_x=0
    count_y=0

    for row in board :
        for cell in row :
            if cell == X :
                count_x += 1
            elif cell == O :
                count_y += 1

    if count_x == count_y :
        return X
    else:
        return O


def actions(board):
    possible_action = set()

    for i in range(3) :
        for j in range (3) :

             if board[i][j] == EMPTY :
                possible_action.add((i,j))

    return possible_action




def result(board, action):

    if action not in actions(board) :
        raise Exception("Invalid action")

    new_board = copy.deepcopy(board)

    i,j = action

    new_board[i][j] = player(board)

    return new_board








def winner(board):
    # Horizontal
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != EMPTY:
            return board[i][0]

    # Vertical
    for j in range(3):
        if board[0][j] == board[1][j] == board[2][j] != EMPTY:
            return board[0][j]

    # First diagonal
    if board[0][0] == board[1][1] == board[2][2] != EMPTY:
        return board[0][0]

    # Second diagonal
    if board[0][2] == board[1][1] == board[2][0] != EMPTY:
        return board[0][2]

    return None


def terminal(board):
    if winner(board) :
        return True

    for row in board :
        for cell in row :
            if cell == EMPTY :
                return False
    return True

def utility(board):

    if winner(board) == X:
        return 1

    elif winner(board) == O:
        return -1

    else:
        return 0

def max_value(board):

    if terminal(board):
        return utility(board)

    v = -float("inf")

    for action in actions(board):
        v = max(v, min_value(result(board, action)))

    return v

def min_value(board):

    if terminal(board):
        return utility(board)

    v = float("inf")

    for action in actions(board):
        v = min(v, max_value(result(board, action)))

    return v


def minimax(board):

    if terminal(board):
        return None

    best_action = None

    if player(board) == X:

        v = -float("inf")

        for action in actions(board):

            score = min_value(result(board, action))

            if score > v:
                v = score
                best_action = action

    else:

        v = float("inf")

        for action in actions(board):

            score = max_value(result(board, action))

            if score < v:
                v = score
                best_action = action

    return best_action

