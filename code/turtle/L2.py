
import turtle

s = turtle.Screen()
s.bgcolor("gray")
t = turtle.Turtle()
t.pensize(3)
t.speed(100)

t.goto(-100, -100)
t.color("black", "yellow")
t.begin_fill()
for i in range(4):
    t.forward(200)
    t.left(90)
t.end_fill()
t.penup()
t.goto(-100, 100)
t.setheading(0)
t.pendown()
t.color("black", "sky blue")
t.begin_fill()
for i in range(3):
    t.forward(200)
    t.left(120)
t.end_fill()
s.bgcolor("gray")

 
sun_x = 230
sun_y = 170
radius = 60
 
# Sun body. circle() starts at the BOTTOM edge, so start below the center.
t.penup()
t.goto(sun_x, sun_y - radius)
t.pendown()
t.color("orange", "yellow")
t.begin_fill()
t.circle(radius)
t.end_fill()
heading=0
# Rays: 12 of them, evenly spaced around the sun
t.pensize(3)
for i in range(24):
    t.penup()
    t.goto(sun_x, sun_y)
    t.setheading(heading)
    t.forward(radius + 10)
    t.pendown()
    t.forward(30)
    heading+=15

#=====
t.penup()
t.goto(0,0)
t.goto(-80,-100)
t.pendown()
t.pencolor("black")
t.setheading(0)
t.color("black","purple")
t.begin_fill()
for i in range(2):
    t.forward(40)
    t.left(90)
    t.forward(100)
    t.left(90)
t.end_fill()
#=======
t.penup()
t.goto(30,0)
t.setheading(0)
t.pendown()
t.color("black","white")
t.begin_fill()
for i in range(2):
    t.forward(60)
    t.left(90)
    t.forward(30)
    t.left(90)
t.end_fill()





t.hideturtle()
turtle.done()

