# password=0
# user_password="ghostbyte3"
# attempts=0
# while True:
#     while password != user_password:
#         if attempts >= 3:
#             print("You have been locked out")
#             print("you computer will self destruct in T minus 5")
#             count=5
#             while count > 0:
#                 print(count)
#                 count -= 1
#             print("self destructing")
#             break
#     password=input("Enter the password: ")
#     if password == user_password:
#         print("welcome")
#         break
#     attempts += 1
#     print(f"you have used {attempts} of your 3")
#     print("Incorrect password, try again")
# groceries=["milk", "eggs", "toast"]
# command=input("show add del or quit: ")
# command=command.lower()
# while True:
#     n=0
#     if command=="quit":
#         break
#     elif command=="add":
#         user=input("enter item to add: ")
#         groceries.append(user)
#     elif command=="show":
#         for i in groceries:
#             n+=1
#             print(f"{n}. {i}")
#     elif command=="del":
#         user=int(input("enter item to delete: "))
#         user=user-1
#         if user >= 1 and user <= len(groceries):
#             groceries.pop(user)
#         else:
#             print("invalid")
#     else:
#         print("invalid command")
#     command=input("show add del or quit: ")
# print("killed")
import random
heads=0
tails=0
choice=input("play or quit: ")
while True:
    choice=choice.lower()
    if choice=="play":
        ran_num=random.randint(1,3)
        if ran_num==1:
            heads+=1
            print("heads")
        elif ran_num==2:
            tails+=1
            print("tails")
        else:
            print("Joker you lose")
            break
    elif choice=="quit":
        break
    else:
        print("invalid")
        
print(f"{heads} heads, {tails} tails")
        
