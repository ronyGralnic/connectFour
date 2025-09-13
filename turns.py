

class Turns:

    def __init__(self):


        self.values = {
            0 : "player1",
            1 : "player2"
        }

        self.turn = self.values[0]



    def changeTurn(self):

        reverse = {value: key for key, value in self.values.items()}

        indexTurn = reverse[self.turn]

        self.turn = self.values[(indexTurn + 1 )  % 2]

