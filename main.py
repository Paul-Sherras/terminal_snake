UP = (0, 1)

class Snake:
    def __init__(self, body, direction):
        self.body = body
        self.direction = direction

    def take_step(self, position):
        self.body = self.body[1:] + [position]

    def set_direction(self, direction):
        self.direction = direction

    def head(self):
        return self.body[-1]

class Apple:
    pass

class Game:
    def __init__(self, height, width):
        self.height = height
        self.width = width
    # We could also pass the snake's initial
    # body and direction into the constructor
    # for `Game` to make it easier to
    # configure. For now let's hardcode them.
        self.snake = Snake([(0, 0), (0, 1), (2 , 0), (3, 0)], UP)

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
