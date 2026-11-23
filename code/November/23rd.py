while True:
    choice=input("Enter hi or quit: ")
    choice=choice.lower()
    if choice == "quit":
        break
    elif choice == "hi":
        print("Hello World")
    else:
        print("invalid")
print("quiting")
groceries=["milk","eggs","bread"]
while True:
    command=int(input("1 for add, 2 for show or 3 for quit: "))
    n=0
    if command == 3:
        break
    elif command == 2:
        for i in groceries:
            n+=1
            print(f"{n}. {i}")
    elif command ==1:
        choice=input("Enter item: ")
        groceries.append(choice)
        print(f"added {choice}")
    else:
        print("invalid")
n=0
for i in groceries:
        n+=1
        print(f"{n}. {i}")

games = ["Minecraft", "Roblox", "Fortnite"]
while True:
    command = input("show or quit: ")
    if command == "quit":
        break
    elif command == "show":
        number = 1
        for game in games:
            print(f"{number}. {game}")
            number = number+1
print("Bye!")