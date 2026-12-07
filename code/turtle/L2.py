
import turtle

s = turtle.Screen()
s.bgcolor("lightblue")
t = turtle.Turtle()
t.pensize(3)

t.goto(-100, -100)
t.color("black", "tan")
t.begin_fill()
for i in range(4):
    t.forward(200)
    t.left(90)
t.end_fill()
t.penup()
t.goto(-100, 100)
t.setheading(0)
t.pendown()
t.color("black", "red")
t.begin_fill()
for i in range(3):
    t.forward(200)
    t.left(120)
t.end_fill()

t.hideturtle()
#
import turtle
 
s = turtle.Screen()
s.bgcolor("lightblue")
t = turtle.Turtle()
t.speed(0)
 
sun_x = -200
sun_y = 150
radius = 60
 
# Sun body. circle() starts at the BOTTOM edge, so start below the center.
t.penup()
t.goto(sun_x, sun_y - radius)
t.pendown()
t.color("orange", "yellow")
t.begin_fill()
t.circle(radius)
t.end_fill()
 
# Rays: 12 of them, evenly spaced around the sun
t.pensize(3)
for i in range(12):
    t.penup()
    t.goto(sun_x, sun_y)
    t.setheading(i * sun_y)
    t.forward(radius + 10)
    t.pendown()
    t.forward(30)
 
t.hideturtle()
turtle.done()

