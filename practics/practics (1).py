# from turtle import *
# from random import randint
# bgcolor("black")
# speed (0)
# x = 1
# while x < 400:
#     r = randint(0,255)
#     g = randint(0,255)
#     b = randint(0,255)
#     colormode(255)
#     pencolor(r,g,b)
#     fd (50+x)
#     rt (70)
#     x+=1
# home()


# from turtle import *
# speed(0)
# color("red","green")
# begin_fill()
# while True:
#     fd(200)
#     rt(170)
#     if abs(pos()) < 1:
#         break
# end_fill()   
# color("yellow") 
# done()


n= 5
i = 1
for i in range (n+1):
    for j in range(i+1):
        print("*",end="")
        j+=1
