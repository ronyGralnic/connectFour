
class Player:

    def __init__(self, id):

        self.ID = id

    def dropPiece(self, board, row, col, piece):
        board.board[row][col] = piece
