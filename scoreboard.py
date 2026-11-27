
from turtle import Turtle

ALIGNMENT = "center"
FONT = ("Arial", 13, "normal")


class ScoreBoard(Turtle):
    def __init__(self):
        super().__init__()

        with open("data.txt", mode="r") as data:
            self.high_score = int(data.read())

        self.score = 0

        self.penup()
        self.color("white")
        self.goto(0, 260)
        self.hideturtle()

        self.update_score()

    def update_score(self):
        self.clear()
        self.write(
            f"Score: {self.score} | High Score: {self.high_score}",
            align=ALIGNMENT,
            font=FONT
        )

    def game_over(self):
        self.goto(0, 0)
        self.write("GAME OVER", align=ALIGNMENT, font=FONT)

    def reset(self):
        if self.score > self.high_score:
            self.high_score = self.score

            with open("data.txt", mode="w") as data:
                data.write(str(self.high_score))

        self.score = 0
        self.update_score()

    def score_addition(self):
        self.score += 1
        self.update_score()

