# letters=["a", "b", "c", "d"]
# num=7
# for i in letters:
#     num+=7
#     print(num)


# #together
# snacks=["Chips", "salsa"]
# new_snack = input("Add Snack: ")
# snacks.append(new_snack)
# for snack in snacks:
#     print(f"snacks: {snack}")



# #on own
# games = ["Minecraft", "Roblox", "Tloz"]
# choice_game=input("Add Game: ")
# games.append(choice_game)
# for game in games:
#     print(f"Now Playing {game}")

#____________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________
# groceries=["Chips", "Tea", "Chicken"]
# user_add=input("Item from the store: ")
# groceries.append(user_add)
# #use .append to add it to the list
# for grocery in groceries:
#     print(f"Grocries {grocery}")

# #medium
# items=["Controller", "Usb expanion card", "Computer", "Keyboard"]
# count=1
# for list in items:
#     print(f"Item {list} count is {count}")
#     count+=1
# remove=int(input("Which is deleted: "))
# removed_item=items.pop(remove - 1)
# count_2=1
# for list in items:
#     print(f"Item {list} count is {count_2}")
#     count_2+=1

# #hard 
# inventory=["Med Pack", "Needle", "Pistol"]
# user_1=input("Add one item: ")
# user_2=input("Add one item: ")
# count=1
# #the first section to print the added list
# inventory.append(user_1)
# inventory.append(user_2)
# for items in inventory:
#     print(f"{count}. {items}")
#     count+=1
# #deleting section
# user_pop=int(input("Pick an item number: "))
# user_remove=input("Pick an item: ")
# first_removed_item=inventory.pop(user_pop-1)
# inventory.remove(user_remove)
# count=1
# for items in inventory:
#     print(f"{count}. {items}")
#     count+=1
# print(f"{len(inventory)} items in inventory")