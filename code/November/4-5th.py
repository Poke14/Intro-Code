#practice
groceries=["milk", "eggs", "bread", "butter"]
if "pizza" not in groceries:
    print("Add pizza to your list")
else:
    print("Pizza is already in the list")
print("done")
#=======================================================
games=["Call of Duty", "Fortnite", "Minecraft"]
if "Minecraft" in games:
    print("Minecraft is in the list")
else:
    print("Minecraft is not in the list")
print("done")

#=================================================
groceries=["milk", "eggs", "bread", "butter"]
name=input("Enter an item to remove: ")
if name in groceries:
    groceries.remove(name)
    print(f"{name} has been removed from the list")
else:
    print(f"{name} is not in the list")
print(groceries)
print("done")
#========================================================
games=["Call of Duty", "Fortnite", "Minecraft"]
print(games)
for i in games:
    print(i)
    name=input("Enter an item to remove: ")
    if name in games:
        games.remove(name)
        print(f"{name} has been removed from the list")
    else:
        print(f"{name} is not in the list")
        print(games)
print("done")
#=======================================================
groceries=["milk", "eggs", "bread", "butter"]
n=0
for i in groceries:
        n+=1
        print(f"{n}. {i}")
name=(input("Enter an item to remove: "))
name=int(name)
n=0
if name >= 1 and name <= len(groceries):
        removed=groceries.pop(name-1)
        print(f"removed{removed}")
else:
        print(f"invalid number")
for i in groceries:
        n+=1
        print(f"{n}. {i}")
        break
print("done")
#=========================================================
games=["Call of Duty", "Fortnite", "Minecraft"]
n=0
for i in games:
    n+=1
    print(f"{n}. {i}")
name=input("Enter an item to remove: ")
name=int(name)
n=0
if name >= 1 and name <= len(games):
        removed=games.pop(name-1)
        print(f"removed{removed}")
else:
        print(f"invalid number")
for i in games:
        n+=1
        print(f"{n}. {i}")
print("done")
print("========================================================")
#===================================================================================================================
groceries=["milk", "eggs", "bread", "butter"]
command=input("Type: add, show, or delete:")
user_item=(input("Enter an item: "))
if command=="add":
    groceries.append(user_item)
    print(f"added {user_item}.")
elif command=="show":
    print(groceries)
elif command=="delete":
    if user_item in groceries:
        groceries.remove(user_item)
        print(f"deleted {user_item}.")
        print(groceries)
        print("this is list")
    else:
        print(f"{user_item} is not in the list")
        print(groceries)
        print("this is list")
else:
    print("Invalid command")
print("done")
#========================================================
games=["Call of Duty", "Fortnite", "Minecraft"]
user_item=(input("Enter an item: "))
command=input("Type: add, show, or delete:")
if command=="add":
    games.append(user_item)
    print(f"added {user_item}.")
elif command=="show":
    print(games)
elif command=="delete":
    if user_item in games:
        games.remove(user_item)
        print(f"deleted {user_item}.")
    else:
        print(f"{user_item} is not in the list")
        print(games)
        print("this is list")
else:
    print("Invalid command")
print("done")
#========================================================
