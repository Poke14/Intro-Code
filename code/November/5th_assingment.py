#easy
list=["pasta","olives","bagels","cherries"]
user_add=input("Enter an item to add: ")
if user_add not in list:
    list.append(user_add)
    print(f"{user_add} has been added to the list")
else:
    print(f"{user_add} is already in the list")
print("done")