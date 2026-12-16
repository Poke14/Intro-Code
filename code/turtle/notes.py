import turtle
heading=0
count=1
s = turtle.Screen()
t = turtle.Turtle()
t.shape("arrow")
colors=["black"]
while True:
    command=input("add or next: ")
    command.lower()
    if command=="add":
        user=input("enter color to add: ")
        colors.append(user)
    elif command=="next":
        break
    else:
        print("invalid")
speed=1
t.penup()
circle_count=0
while True:
    s.bgcolor("gray")
    ammount=int(input("how many times do you want it to run: "))
    choice=input("line or circle or quit: ")
    if choice=="line":
        count=0
        t.pencolor("black")
        for i in range(ammount):
            print(count)
            t.pencolor(colors[i%len(colors)])
            t.speed(speed)
            t.setheading(heading)
            t.forward(40+count)
            t.right(123)
            t.forward(40+speed)
            t.goto(0, 0)
            t.forward(40)
            speed+=5
            count+=1
            speed+=2
            heading+=6
            t.pendown()
    elif choice =="circle":
        count=0
        t.pencolor("white")
        for i in range(ammount):
            print(count)
            if heading>=360:
                circle_count+=10
                heading=0
            t.goto(0,0)
            count+=1
            t.speed(500)
            t.pendown()
            t.right(123)
            heading+=6
            t.setheading(heading)
            t.circle(40+circle_count)
    elif choice=="quit":
        break
    else:
        print("invalid")
    circle_count+=20
    heading=0

turtle.done()