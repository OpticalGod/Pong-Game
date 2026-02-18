from turtle import Turtle


class Paddle(Turtle):
    def __init__(self,location):
        super().__init__()
        self.location = location
        self.create()

    def create(self):
        self.shape("square")
        self.shapesize(stretch_wid=5, stretch_len=1)
        self.penup()
        self.color("white")
        self.goto(self.location)

    def up(self):
        new_y = self.ycor() + 20
        if new_y > 260:
            new_y = 260

        self.goto(self.location[0],new_y)

    def down(self):
        new_y = self.ycor() - 20
        if new_y < -260:
            new_y = -260
        self.goto(self.location[0], new_y)
