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
        row_list = []

        for y in range(self.height):
            row = []
            for x in range(self.width):
                row.append(None)
            row_list.append(row)
        return row_list

    def render(self):
        matrix = self.board_matrix()

        top_border = "+" + self.width * "-" + "+"
        print(top_border)
        for row in reversed(matrix):
            display_cells = []

            for cell in row:
                if cell == None: 
                    display_cells.append(" ")

                else:
                    display_cells.append(cell)

            display = "".join(display_cells)            
            print("|" + display + "|")
        print(top_border)
        
        print("Height: " + str(self.height))
        print("Width: " + str(self.width))

game = Game(10,20)
matrix = game.board_matrix()
#snake = game.snake()
print(matrix)
game.render()

# =>
#Height: 10
#Width: 20
