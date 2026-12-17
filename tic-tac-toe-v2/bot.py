"""This is bot class"""

from player import Player

class Bot(Player):
    
    WIN_PATTERNS = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6),
    ]
    
    def __init__(self, symbol, name="Bot"):
        super().__init__(symbol, name)
        
        self.opponent = "X" if symbol == "O" else "O"

    def get_winner(self, board):
        for a, b, c in self.WIN_PATTERNS:
            if board[a] == board[b] == board[c] != "_":
                return board[a]
            
        return None

#Minimax Algorithm   
    def minimax(self, board, is_maximizing):
        
        winner = self.get_winner(board)
        
        # Terminal states
                
        if winner == self.symbol:
            return 1
        
        if winner == self.opponent:
            return -1
        
        if "_" not in board:
            return 0
        
        if is_maximizing:
            
            best_score = float("-inf")
            
            for position in range(9):
                if board[position] == "_":
                    board[position] = self.symbol
                    score = self.minimax(board, False)
                    board[position] = "_"
                    best_score = max(best_score, score)
            return best_score
        
        else:
            
            best_score = float("inf")
            
            for position in range(9):
                if board[position] == "_":
                    board[position] = self.opponent
                    score = self.minimax(board, True)
                    board[position] = "_"
                    best_score = min(best_score, score)
            return best_score
           
# Finding the best move        
    def choose_move(self, board):

        best_score = float("-inf")
        best_move = None

        for position in range(9):

            if board[position] == "_":

                board[position] = self.symbol

                score = self.minimax(board, False)

                board[position] = "_"

                if score > best_score:
                    best_score = score
                    best_move = position

        return best_move

            
        
        
