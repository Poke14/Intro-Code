import turtle
heading=0
import random
ran_count=range(1,21)
ran_limit=range(360,500)
ran_add=range(1,15)
count=0
s = turtle.Screen()
t = turtle.Turtle()
t.shape("arrow")
speed=1
t.penup()
while True:
    count+=1
    if count ==360:
        break
    t.speed(speed+5)
    t.setheading(heading)
    t.forward(100)
    t.right(120)
    t.forward(80)
    t.goto(0, 0)
    heading+=6
    t.forward(80)
    t.pendown()
 
turtle.done()