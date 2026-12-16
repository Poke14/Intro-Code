import turtle
 
s = turtle.Screen()
s.bgcolor("black")
t = turtle.Turtle()
t.color("white")
t.pensize(4)
s.listen()
def clear():
    t.clear()
def up():
    t.setheading(90)
    t.forward(15)
    if t.ycor()>300:
        t.penup()
        t.goto(t.xcor(), -t.ycor())
        t.pendown()
 
def down():
    t.setheading(270)
    t.forward(15)
    if t.ycor()>300:
        t.penup()
        t.goto(t.xcor(), -t.ycor())
        t.pendown()
 
def left():
    t.setheading(180)
    t.forward(15)
    if t.xcor()>300:
        t.penup()
        t.goto(-t.xcor(), t.ycor())
        t.pendown()
def penup():
    t.penup()

def pendown():
    t.pendown()

def right():
    t.setheading(0)
    t.forward(15)
    if t.xcor()>300:
        t.penup()
        t.goto(-t.xcor(), t.ycor())
        t.pendown()

def color1():
    t.color("tomato")

def color2():
    t.color("purple")



s.onkey(up, "Up")
s.onkey(down, "Down")
s.onkey(left, "Left")
s.onkey(right, "Right")
s.onkey(clear, "z")
s.onkey(penup, "u")
s.onkey(pendown, "d")


turtle.done()

