import turtle
s = turtle.Screen()
s.setup(600, 600)
player = turtle.Turtle()
player.shape("turtle")
player.pensize(3)
writer = turtle.Turtle()
writer.hideturtle()
writer.penup()
def make_button(x, y, color, label, action):
   b = turtle.Turtle()
   b.shape("square")
   b.shapesize(2)               # 40 pixels wide
   b.color(color)
   b.penup()
   b.goto(x, y)
   b.onclick(action)                 # run this function when clicked
   writer.goto(x, y - 40)
   writer.write(label, align="center", font=("Arial", 12, "bold"))
def up(x, y):
   player.setheading(90)
   player.forward(25)
   if player.ycor() >= 600:
      player.goto(0,0)
def down(x, y):
   player.setheading(270)
   player.forward(25)
   if player.ycor() < -600:
      player.goto(0,0)
def left(x, y):
   player.setheading(180)
   player.forward(25)
   if player.xcor() < -600:
      player.goto(0,0)
def right(x, y):
   player.setheading(0)
   player.forward(25)
   if player.xcor() > 600:
      player.goto(0,0)
def center(x, y):
   player.goto(0,0)
make_button(0, -130, "cyan", "BLAST", up)
make_button(0, -250, "green", "DOWN", down)
make_button(-70, -190, "green", "LEFT", left)
make_button(70, -190, "green", "RIGHT", right)
make_button(120, -190, "red", "HOME", center)
turtle.done()



