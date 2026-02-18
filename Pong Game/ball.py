from turtle import Turtle
from turtle import Screen
screen = Screen()
class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.y_move = 10
        self.x_move = 10
        self.increase_speed = 0.1
        self.create()

    def create(self):
        self.shape("circle")
        self.penup()
        self.color("white")
        self.speed("fastest")

    def movement(self):
        new_x = self.xcor() + self.x_move
        new_y = self.ycor() + self.y_move
        self.goto(new_x, new_y)

    def wall_hit(self):
        self.y_move *= -1

    def paddle_hit(self):
        self.x_move *= -1
        self.increase_speed *= 0.9

    def reset(self):
        self.goto(0,0)
        self.increase_speed = 0.1
        self.x_move *= -1