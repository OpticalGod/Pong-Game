from turtle import Turtle
Y_POS = 260

class Display(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.speed("fastest")
        self.x_pos = 30
        self.scores_left = 0
        self.scores_right = 0


    def scores(self):
        self.clear()
        self.goto(0-self.x_pos, Y_POS)
        self.write(f"{self.scores_left}", False, align="center", font=("Arial", 20, "bold"))
        self.goto(0+self.x_pos, Y_POS)
        self.write(f"{self.scores_right}", False, align="center", font=("Arial", 20, "bold"))
        self.divider()

    def divider(self):
        self.goto(0,-300)
        self.setheading(90)
        while not self.ycor() == 300:
            self.pendown()
            self.forward(10)
            self.penup()
            self.forward(10)
