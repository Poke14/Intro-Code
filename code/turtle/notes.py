import turtle
heading=0
import random
ran_count=range(1,21)
ran_limit=range(360,500)
ran_add=range(1,15)
count=1
s = turtle.Screen()
t = turtle.Turtle()
# t.shape("arrow")
# speed=1
# t.penup()
# while True:
#     count+=1
#     if count ==120:
#         break
#     speed+=2
#     t.speed(speed)
#     t.setheading(heading)
#     t.forward(100+count)
#     t.right(120+count)
#     t.forward(80+count)
#     t.goto(0, 0)
#     heading+=6
#     t.forward(80)
#     t.pendown()
# print(speed)
# t.color("gold", "black")
# t.begin_fill()
# t.speed(50)
# for i in range(2):
#     t.left(150)
#     t.forward(90)
#     t.left(60)
#     t.forward(90)
# t.end_fill()
#=========
t.goto(0,0)
t.dot(12)
n=0
for i in range(14):
    circle=36+n
    center=circle/-1
    t.penup()
    t.goto(0,center)
    t.pendown()
    t.pencolor("red")
    t.circle(circle)
    n+=6



 
turtle.done()