import turtle

s = turtle.Screen()
t = turtle.Turtle()
t.pensize(10)
t.pencolor("red")
#the T
t.penup()
t.goto(-90,0)
t.pendown()
t.setheading(0)
t.forward(50)
t.forward(-100)
t.forward(50)
t.setheading(270)
t.forward(100)
t.penup()
t.setheading(0)
t.forward(45)
t.dot(18)
# The O
t.pencolor("gold")
t.penup()
t.goto(90,0)              # an O starts at its BOTTOM
t.setheading(0)           # face right
t.pendown()
t.circle(-50)
t.penup()
t.setheading(270)
t.forward(100)
t.setheading(0)
t.forward(45)
t.dot(18)               # a full circle, 100 tall
t.hideturtle()
turtle.done()

