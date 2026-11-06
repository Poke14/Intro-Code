#practice
groceries=["milk", "eggs", "bread", "butter"]
if "pizza" not in groceries:
    print("Add pizza to your list")
else:
    print("Pizza is already in the list")
#=======================================================
games=["Call of Duty", "Fortnite", "Minecraft"]
if "Minecraft" in games:
    print("Minecraft is in the list")
else:
    print("Minecraft is not in the list")

#=================================================
groceries=["milk", "eggs", "bread", "butter"]
name=input("Enter an item to remove: ")
if name in groceries:
    groceries.remove(name)
    print(f"{name} has been removed from the list")
else:
    print(f"{name} is not in the list")
print(groceries)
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
#===================================================================================================================
groceries=["milk", "eggs", "bread", "butter"]
user_item=(input("Enter an item: "))
command=input("Type: add or show:")
if command=="add":
    groceries.append(user_item)
    print(f"added {user_item}.")
elif command=="show":
    print(groceries)
else:
    print("Invalid command")
#========================================================
games=["Call of Duty", "Fortnite", "Minecraft"]
user_item=(input("Enter an item: "))
command=input("Type: add or show:")
games.append(user_item)
if command=="add":
    print(f"added {user_item}.")
elif command=="show":
    print(games)
else:
    print("Invalid command")