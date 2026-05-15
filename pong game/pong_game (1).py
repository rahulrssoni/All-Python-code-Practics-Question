import turtle

window = turtle.Screen()
window.title("pong game")
window.setup( width = 600, height =500)
window.bgcolor("black")
window.tracer(0)

paddle_on_left = turtle.Turtle()
paddle_on_left.speed(0)
paddle_on_left.shape("square")
paddle_on_left.color("white")
paddle_on_left.shapesize(stretch_wid=6, stretch_len=2)
paddle_on_left.penup()
paddle_on_left.goto(-280,0)

paddle_on_right = turtle.Turtle()
paddle_on_right.speed(0)
paddle_on_right.shape("square")
paddle_on_right.color("white")
paddle_on_right.shapesize(stretch_wid=6, stretch_len=2)
paddle_on_right.penup()
paddle_on_right.goto(280,0)


ball = turtle.Turtle()
ball.speed(0)
ball.shape("square")
ball.color("white")
ball.shapesize(stretch_wid=1,stretch_len=1)
ball.goto(0,0)
ball.penup()

ball.dx = 0.2
ball.dy = 0.2

def left_up():
    y = paddle_on_left.ycor()
    paddle_on_left.sety(y + 20)

def left_down():
    y = paddle_on_left.ycor()
    paddle_on_left.sety(y - 20)

def right_up():
    y = paddle_on_right.ycor()
    paddle_on_right.sety(y + 20)

def right_down():
    y = paddle_on_right.ycor()
    paddle_on_right.sety(y - 20)
    
window.listen()
window.onkeypress(left_up, "w")
window.onkeypress(left_down, "s")
window.onkeypress(right_up, "Up")
window.onkeypress(right_down, "Down")

while True:
    window.update()
    
    ball.setx(ball.xcor() + ball.dx)
    ball.sety(ball.ycor() + ball.dy)
    
    if ball.ycor() > 240:
        ball.sety(240)
        ball.dy *= -1

    if ball.ycor() < -240:
        ball.sety(-240)
        ball.dy *= -1

    
    if ball.xcor() > 290:
        ball.goto(0, 0)
        ball.dx *= -1

    if ball.xcor() < -290:
        ball.goto(0, 0)
        ball.dx *= -1
        
    if (260 < ball.xcor() < 280) and (paddle_on_right.ycor() - 50 < ball.ycor() < paddle_on_right.ycor() + 50):
        ball.setx(260)
        ball.dx *= -1

    if (-280 < ball.xcor() < -260) and (paddle_on_left.ycor() - 50 < ball.ycor() < paddle_on_left.ycor() + 50):
        ball.setx(-260)
        ball.dx *= -1