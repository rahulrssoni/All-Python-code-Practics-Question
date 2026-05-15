import time
import turtle
from random import randint

# Setup screen
win = turtle.Screen()
win.title("Turtle Race")
win.bgcolor("forestgreen")

# Title
pen = turtle.Turtle()
pen.hideturtle()
pen.color("white")
pen.penup()
pen.goto(600,600)
pen.write("Turtle Race", font=("Arial", 30, "bold"))

# Draw track
track = turtle.Turtle()
track.hideturtle()
track.penup()
track.goto(-400, -180)
track.color("chocolate")
track.begin_fill()
track.pendown()
for _ in range(2):
    track.forward(800)
    track.right(90)
    track.forward(300)
    track.right(90)
track.end_fill()

# Create turtles
colors = ["red", "blue", "yellow", "white", "black", "pink"]
turtles = []

y_pos = [-100, -70, -40, -10, 20, 50]

for i in range(6):
    t = turtle.Turtle()
    t.shape("turtle")
    t.color(colors[i])
    t.penup()
    t.goto(-380, y_pos[i])
    turtles.append(t)

# Race
winner = None
while True:
    for t in turtles:
        move = randint(1, 10)
        t.forward(move)

        if t.xcor() > 380:
            winner = t.pencolor()
            break
    if winner:
        break

# Display winner
pen.goto(-100, 0)
pen.write(f"{winner} turtle wins!", font=("Arial", 20, "bold"))

# Finish
turtle.done()