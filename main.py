from board import Board
from turns import Turns
from  player import Player

import pygame

if __name__ == '__main__':

    pygame.init()

    currBoard = Board()
    currTurn = Turns()

    player1 = Player(1)
    player2 = Player(2)

    gameOverFlag = False

    #as long as someone didn't connect 4
    while not gameOverFlag:
        #Ask for player1 input:
        if currTurn.turn == "player1":
            currCol = int(input("Player 1, Make your Selection (0-6)"))

            if currBoard.isValidLocation(currCol):
                nextOpenRow = currBoard.getNextOpenRow(currCol)
                player1.dropPiece(currBoard, nextOpenRow, currCol, player1.ID)

                if currBoard.findWinner(player1.ID):
                    print("Player 1 WON!")
                    gameOverFlag = True


        #Ask for player2 input:
        else:
            currCol = int(input("Player 2, Make your Selection (0-6)"))

            if currBoard.isValidLocation(currCol):
                nextOpenRow = currBoard.getNextOpenRow(currCol)
                player2.dropPiece(currBoard, nextOpenRow, currCol, player2.ID)


                if currBoard.findWinner(player2.ID):
                    print("Player 2 WON!")
                    gameOverFlag = True


        currTurn.changeTurn()
        currBoard.printBoard()





