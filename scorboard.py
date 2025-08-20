from turtle import Turtle
ALIGNMENT = "center"
FONT = ("Courier", 24, "normal")

class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.score = 0
        self.high_score = self.read_high_score()
        self.hideturtle()
        self.color("white")
        self.penup()
        self.goto(0, 280)
        self.update_score()

    def read_high_score(self):
        with open("data.txt", "r") as file:
            return int(file.read())

    def save_high_score(self):
        with open("data.txt", "w") as file:
            file.write(str(self.high_score))

    def update_score(self):
        self.clear()
        self.goto(0, 260)
        self.write(f"Score: {self.score} High Score: {self.high_score
        }", align=ALIGNMENT, font=FONT)

    def reset_score(self):
        if self.score > self.high_score:
            self.high_score = self.score
            self.save_high_score()
        self.score = 0
        self.update_score()

    def increase_score(self):
        self.score += 1
        self.update_score()