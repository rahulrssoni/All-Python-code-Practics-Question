import turtle
import time
import random

delay = 0.1


score = 0
high_score = 0


wn = turtle.Screen()
wn.title("Snake game")
wn.bgcolor("blue")
wn.setup(width = 600,height = 600)
wn.tracer(0)

head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("orange")
head.penup()
head.goto(0, 0)
head.direction = "stop"

food =turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("yellow")
food.penup()
food.goto(0, 100)

segments = []

pen = turtle.Turtle() 
pen.speed(0)
pen.shape("square")
pen.color("black")
pen.penup()
pen.hideturtle()
pen.goto(0, 270)
pen.write("Score: 0   high Score: 0",align = "center", font =("Arial",20,"normal" ))

def go_up():
    head.direction = "up"
    
def go_down():
    head.direction = "down"
        
def go_left():
    head.direction = "left"

def go_right():
    head.direction = "right" 
       
    
def move():
    if head.direction =="up":
        y = head.ycor()
        head.sety(y + 20)

    elif head.direction =="down":
        y = head.ycor()
        head.sety(y - 20)

    elif head.direction =="left":
        x = head.xcor()
        head.setx(x - 20)
    
    elif head.direction =="right":
        x = head.xcor()
        head.setx(x + 20)

wn.listen()
wn.onkeypress(go_up,"w")
wn.onkeypress(go_down,"s")
wn.onkeypress(go_left,"a")
wn.onkeypress(go_right,"d")

# wn.tracer(False)
while True:
    wn.update()    

    if head.xcor() > 290 or head.xcor()<-290 or head.ycor() > 290 or  head.ycor() <-290:
        time.sleep(1)
        head.goto(0, 0)
        head.direction = "stop"
        
        score = 0
        delay = 0.1
        pen.clear()
        pen.write("Score: {}  High Score: {}".format(score, high_score), align="center", font=("Arial", 24, "bold"))
    
    if head.distance(food) < 20:
        x = random.randint(-280, 280)
        y = random.randint(-280, 280)
        food.goto(x,y) 
    
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("red")    
        new_segment.penup()
        segments.append(new_segment)
        
        
        
        score +=10
        
        if score > high_score:
            high_score = score
            
        delay -= 0.001 
        pen.clear()
        pen.write("Score: {}   high Score: {} ".format(score, high_score),align = "center", font =("Arial",20,"normal" ))
    
    for index in range(len(segments)- 1, 0, -1):
        x = segments[index-1].xcor()
        y = segments[index-1].ycor()
        segments[index].goto(x, y)
    
    if len(segments) > 0:
        x = head.xcor()
        y = head.ycor()
        segments[0].goto(x, y)
        
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  
    move()
    
    for segment in segments:
        if segment.distance(head) < 20:
            time.sleep(1)
            head.goto(0, 0)
            head.direction = "stop"
            
            for segment in segments:
                segment.goto(1000, 1000)
            segments.clear() 
        
    
    
    
    time.sleep(delay)
    
    


turtle.done()