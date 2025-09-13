import numpy as np
import pygame.draw


class Board:
    def __init__(self):

        self.rows = 6
        self.cols = 7
        self.boardSize = (self.rows,self.cols)

        self.board = np.zeros(self.boardSize)







    def isValidLocation(self, plrColSelection):
        """

        as long as a col at the board has an empty top: all good
        :param plrColSelection: the column that a player chose to drop piece in
        :return: True/False
        """
        topEntry = self.board[self.rows-1][plrColSelection]

        return topEntry == 0

    def getNextOpenRow(self, plrColSelection):
        """

        find the next empty enry in a board, given a column
        :param plrColSelection:
        :return: int as thw row to be empty
        """
        for row in range(self.rows):

            # board[row][col] = 0 means empty entry, so the first entry to be as such:
            if self.board[row][plrColSelection] == 0:

                return row
    def printBoard(self):
        print(np.flip(self.board, 0))

    def findWinner(self, piece):

        #winning in horizontals?
        for col in range(self.cols-3):
            for row in range(self.rows):

                if self.board[row][col] == piece and self.board[row][col+1] == piece and self.board[row][col + 2] == piece and self.board[row][col + 3] == piece:
                    return  True

        #winning in verticals?
        for col in range(self.cols):
            for row in range(self.rows-3):

                if self.board[row][col] == piece and self.board[row+1][col] == piece and self.board[row+2][col] == piece and self.board[row + 3][col] == piece:
                    return True





        #winning in positively sloped diagonals
        for col in range(self.cols):
            for row in range(self.rows-3):

                if self.board[row][col] == piece and self.board[row+1][col+1] == piece and self.board[row+2][col+2] == piece and self.board[row + 3][col+3] == piece:
                    return True


        #winning in negatively sloped diagonals
        for col in range(self.cols-3):
            for row in range(3, self.rows):

                if self.board[row][col] == piece and self.board[row-1][col] == piece and self.board[row-2][col] == piece and self.board[row - 3][col] == piece:
                    return True


    #---------------------------------------------------------
    #GUIs:







