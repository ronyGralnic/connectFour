import  pygame

from board import Board
class GameWindow:

    def __init__(self, board):
        pygame.init()

        self.squareSize = 100

        self.board = board

        self.width = self.board.cols * self.squareSize
        self.height = (self.board.rows+1) * self.squareSize

        self.size = (self.width, self.height)

        self.screen = pygame.display.set_mode(self.size)

        # GUI:
        self.blueColor = (0, 0, 255)  # RGB: BLUE
        self.blackColor = (0, 0, 0)  # RGB : BLACK
        self.redColor = (255,0,0) # RGB : RED
        self.yellowColor = (255,255,0) # RGB : YELLOW

        self.radius = int(0.95*(self.squareSize/2))

        self.font =pygame.font.SysFont("monospace", 75)

    def drawBoard(self):
        for col in range(self.board.cols):
            for row in range(self.board.rows):
                """
                    drawing rects, in each drwaing circles:
                """
                pygame.draw.rect(self.screen, self.blueColor, (col*self.squareSize,row*self.squareSize+self.squareSize, self.squareSize, self.squareSize))

                pygame.draw.circle(self.screen, self.blackColor,(int(col*self.squareSize+(self.squareSize/2)),int(row*self.squareSize+self.squareSize+(self.squareSize/2))),self.radius )


        for col in range(self.board.cols):
            for row in range(self.board.rows):
                if self.board.board[row][col] == 1:
                    pygame.draw.circle(self.screen, self.redColor,(int(col*self.squareSize+(self.squareSize/2)),self.height - int(row*self.squareSize+(self.squareSize/2))),self.radius )

                elif self.board.board[row][col] == 2: #2
                    pygame.draw.circle(self.screen, self.yellowColor,(int(col*self.squareSize+(self.squareSize/2)),self.height - int(row*self.squareSize+(self.squareSize/2))),self.radius )


        pygame.display.update()