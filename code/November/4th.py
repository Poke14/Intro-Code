#practice
groceries_old_1=["milk", "eggs", "bread", "butter"]
if "pizza" not in groceries_old_1:
    print("Add pizza to your list")
else:
    print("Pizza is already in the list")
#=======================================================
games_old_1=["Call of Duty", "Fortnite", "Minecraft"]
if "Minecraft" in games_old_1:
    print("Minecraft is in the list")
else:
    print("Minecraft is not in the list")

#=================================================
groceries_old_2=["milk", "eggs", "bread", "butter"]
name=input("Enter an item to remove: ")
if name in groceries_old_2:
    groceries_old_2.remove(name)
    print(f"{name} has been removed from the list")
else:
    print(f"{name} is not in the list")
print(groceries_old_2)
#========================================================
games_old_2=["Call of Duty", "Fortnite", "Minecraft"]
print(games_old_2)
for i in games_old_2:
    print(i)
    name=input("Enter an item to remove: ")
    if name in games_old_2:
        games_old_2.remove(name)
        print(f"{name} has been removed from the list")
    else:
        print(f"{name} is not in the list")
        print(games_old_2)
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
    