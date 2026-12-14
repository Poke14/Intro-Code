import turtle
 
s = turtle.Screen()
s.bgcolor("black")
t = turtle.Turtle()
t.speed(0)
t.pensize(2)
colors = ["cyan", "magenta", "gold"]
 
for i in range(36):                  # 36 copies of the shape
    t.pencolor(colors[i % len(colors)])
    for side in range(6):          # one hexagon
        t.forward(80)
        t.left(60)
    t.left(i)                      # spin a little before the next copy
 
t.hideturtle()
turtle.done()
