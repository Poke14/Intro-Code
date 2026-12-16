import turtle
#at least 2 functions
#at least 1 of them has 2 or more veriables
# at least 6 function calls
# at least one function used for 3 or more dif parts
# comments lableing each part 
s = turtle.Screen()
t = turtle.Turtle()
t.speed(0)
#GALLARY
def bot(x, y, width, height, color):
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.pendown()
    t.color("black", color)
    for i in range(4):
        t.begin_fill()
        t.forward(width)
        t.left(90)
        t.forward(height)
        t.left(90)
        t.end_fill()
def draw_socket(x,y):
   t.pencolor("white")
   t.penup()
   t.goto(x,y)
   t.pendown()
   t.dot(10)

def draw_gadget(x, y, length, color):
   t.penup()
   t.goto(x,y)
   t.pendown()
   t.color("black", color)
   for i in range(6):
    t.begin_fill()
    t.forward(length)
    t.right(360/6)
    t.end_fill()
#parts
draw_gadget(50, -60, 12, "gray") #bolt
bot(-50, 0, 100, 120, "gray")      # body
bot(-35, 120, 70, 60, "silver")    # head
bot(-45, -80, 30, 80, "blue")      # left leg
bot(15, -80, 30, 80, "blue")      # right leg (mirror the left one)
bot(-80, 40, 30, 70, "gray")      # left arm (same size as the right arm)
bot(50, 40, 30, 70, "gray")        # right arm
bot(-5, 180, 15, 15, "orange") #Anenia
draw_socket(-20,100)#light 1
draw_socket(-5,150)#light 2
 
t.hideturtle()
turtle.done()

