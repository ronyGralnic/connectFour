import math
import sys

import pygame.event

from board import Board
from  gamewindow import GameWindow
from turns import  Turns
from player import Player

if __name__ == "__main__":

    currBoard = Board()
    currGameWindow = GameWindow(currBoard)

    currTurn = Turns()
    player1 = Player(1)
    player2 = Player(2)

    gameOverFlag = False

    currGameWindow.drawBoard()
    # as long as someone didn't connect 4
    while not gameOverFlag:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

            if event.type == pygame.MOUSEMOTION:
                pygame.draw.rect(currGameWindow.screen, currGameWindow.blackColor, (0,0, currGameWindow.width, currGameWindow.squareSize))

                xPosition = event.pos[0]
                if currTurn.turn == "player1":
                    pygame.draw.circle(currGameWindow.screen, currGameWindow.redColor,(xPosition, int(currGameWindow.squareSize/2)), currGameWindow.radius )
                else:
                    pygame.draw.circle(currGameWindow.screen, currGameWindow.yellowColor,(xPosition, int(currGameWindow.squareSize/2)), currGameWindow.radius )
            pygame.display.update()


            if event.type == pygame.MOUSEBUTTONDOWN:
                pygame.draw.rect(currGameWindow.screen, currGameWindow.blackColor, (0,0, currGameWindow.width, currGameWindow.squareSize))

                # Ask for player1 input:
                if currTurn.turn == "player1":

                    #xPostion is between 0 to gamewindow.width = 700
                    xPosition = event.pos[0]
                    currCol = int(math.floor(xPosition / currGameWindow.squareSize))

                    if currBoard.isValidLocation(currCol):
                        nextOpenRow = currBoard.getNextOpenRow(currCol)
                        player1.dropPiece(currBoard, nextOpenRow, currCol, player1.ID)

                        if currBoard.findWinner(player1.ID):
                            label = currGameWindow.font.render("Player 1 WON!!",1, currGameWindow.redColor)
                            currGameWindow.screen.blit(label, (40,10))
                            gameOverFlag = True
                    # Ask for player2 input:
                else:
                    xPosition = event.pos[0]
                    currCol = int(math.floor(xPosition / currGameWindow.squareSize))

                    if currBoard.isValidLocation(currCol):
                            nextOpenRow = currBoard.getNextOpenRow(currCol)
                            player2.dropPiece(currBoard, nextOpenRow, currCol, player2.ID)

                            if currBoard.findWinner(player2.ID):
                                label = currGameWindow.font.render("Player 2 WON!!", 1, currGameWindow.yellowColor)
                                currGameWindow.screen.blit(label, (40, 10))
                                gameOverFlag = True

                currTurn.changeTurn()
                currBoard.printBoard()
                currGameWindow.drawBoard()

                if gameOverFlag == True:
                    pygame.time.wait(3000)
