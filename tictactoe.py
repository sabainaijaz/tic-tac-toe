"""
Tic Tac Toe Player
"""

import math
import copy 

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
    """
    Returns player who has the next turn on a board.
    """ 

    if (board == initial_state()): # If board is empty
        return X
    
    elif (terminal(board)): # If game is over
        return None
    
    elif (sum(row.count(X) for row in board) > sum(row.count(O) for row in board)): # if there's mrore X than 0
        return O 
    
    else: # if there's same num of O or X 
        return X 


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """

    if (terminal(board)): # if game is over 
        return set() 
    
    return {(i, j) for i, row in enumerate(board) for j, spot in enumerate(row) if spot == EMPTY}

def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    board2 = copy.deepcopy(board)

    if (action[0] < 0 or action[0] >= len(board)): 
        if (action[1] < 0 or action[1] >= len(board[action[0]])):
            raise IndexError
        
    if (board[action[0]][action[1]] is not EMPTY):
        raise ValueError
    
    player1 = player(board)

    board2[action[0]][action[1]] = player1

    return board2 

def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    pattern = [ # possible winner board states
        ((0,0), (0,1), (0,2)), ((1,0), (1,1), (1,2)), ((2,0), (2,1), (2,2)),
        ((0,0), (1,0), (2,0)), ((0,1), (1,1), (2,1)), ((0,2), (1,2), (2,2)),
        ((0,0), (1,1), (2,2)), ((0,2), (1,1), (2,0))
    ]

    for (ai, aj), (bi, bj), (ci, cj) in pattern:
        if board[ai][aj] is not EMPTY and board[ai][aj] == board[bi][bj] == board[ci][cj]:
            return board[ai][aj]
            
    return None 

def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    winner1 = winner(board)

    if winner1 is None:
        for i in board:
            for j in i:
                if j == EMPTY:
                    return False
                
    return True


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    winner1 = winner(board)

    if winner1 == X:
        return 1
    elif winner1 == O:
        return -1
    
    return 0

def minimax_helper(board, max_player):
    if (terminal(board)):
        return utility(board)
    
    if max_player: # x is maximising -> needs the best score 
        maxscore = -math.inf
        for action in actions(board): # trying every possible move
            newboard = result(board, action)
            score = minimax_helper(newboard, False)
            maxscore = max(maxscore, score)
        return maxscore
    else: # o is minimising -> needs the lowest score
        maxscore = math.inf
        for action in actions(board):
            newboard = result(board, action)
            score = minimax_helper(newboard, True)
            maxscore = min(maxscore, score)
        return maxscore



def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """

    if (terminal(board)):
        return None 
    
    player_turn = player(board)

    if player_turn == X: # x will maximise (first turn)
        maxscore = -math.inf
        optimal_move = None
        for action in actions(board):
            newboard = result(board, action)
            score = minimax_helper(newboard, False) # optimal score

            if score > maxscore:
                maxscore = score
                optimal_move = action

    else: # o will minimise 
        maxscore = math.inf
        optimal_move = None
        for action in actions(board):
            newboard = result(board, action)
            score = minimax_helper(newboard, True)

            if score < maxscore:
                maxscore = score
                optimal_move = action

    return optimal_move

