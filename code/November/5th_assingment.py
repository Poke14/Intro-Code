#easy
list=["pasta","olives","bagels","cherries"]
user_add=input("Enter an item: ")
if user_add in list:
    print(f"{user_add} in list")
elif user_add=="zap":
    print("secret found")
else:
    print(f"{user_add} is not in list")
print("done")

#medium
medium_list=["jerky","oat milk","avocado","tofu"]
n=0
for i in medium_list:
    n+=1
    print(f"{n}. {i}")
user_del=int(input("Enter Number to delete: "))
if 1 <= user_del and user_del <= len(medium_list):
    medium_list.pop(user_del-1)
    print(f"removed {user_del}")
else:
    print("not in list")
print(medium_list)
#hard
error_codes=["glitch", "Conection Lost", "FILE NOT FOUND"]
command=input("Enter command: ")
if command == "show":
    print(error_codes)
elif command == "add":
    user_add=input("enter item to add")
    error_codes.append(user_add)
    print(f"Added {user_add}")
elif command == "remove":
    user_remove=input("Enter item to remove: ")
    if user_remove in error_codes:
        error_codes.remove(user_remove)
elif command == "number":
    n=0
    for i in error_codes:
        n+=1
        print(f"{n}. {i}")
    number=int(input("enter number to remove: "))
    if number >= 1 and number <= len(error_codes):
        error_codes.pop(number-1)
    else:
        print("invalid number")
else:
    print("Unkown Command")
