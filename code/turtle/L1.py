import turtle

s = turtle.Screen()
t = turtle.Turtle()
s.bgcolor("light blue")
t.pencolor("salmon")
t.pensize(4)
n=0
points=[(-200,-150), (-150, -30), (-152, 42), (74, 175)]
for i in points:
    n+=1
    t.goto(i)
    t.dot(21)
    t.pensize(4+n)
t.penup()
t.goto(184,70)
t.pen()
t.dot(21)
turtle.done()