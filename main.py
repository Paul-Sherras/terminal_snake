class Snake:
    pass

class Apple:
    pass

class Game:
    def __init__(self, height, width):
        self.height = height
        self.width = width

    def board_matrix(self):
        pass # to return a matrix

    def render(self):
        print("Height: " + str(self.height))
        print("Width: " + str(self.width))

game = Game(10,20)
game.render()

# =>
#Height: 10
#Width: 20
