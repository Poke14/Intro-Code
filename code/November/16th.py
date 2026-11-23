# count=0
# user_input=int(input("How many seconds till lift off: "))
# while count <= user_input:
#     print(f"{user_input - count}")
#     count += 0
# print("Lift off!")
# count=0
# lives=3
# while lives > 0:
#     print(f"You have {lives} lives left")
#     lives -= 1
# print("game over")
# gas=int(input("How many gallons of gas do you have? "))
# while gas > 0:
#     print(f"You have {gas} gallons of gas left")
#     gas -= 2
# print("You are out of gas!")
# word = input("Enter quit to stop: ")
# while word != "quit":
#     print(f"You typed {word}")
#     word = input("Enter quit to stop: ")
# print("You typed quit, goodbye!")
total=0
number=int(input("enter a number 0 to stop: "))
while number !=0:
    total = total + number
    number=int(input("enter a number 0 to stop: "))
print(f"the total is {total}")
while total >=0:
    print(f"the total is {total}")
    total -= 1

password=input("Enter the password: ")
user_password="Git_Gud141!"
attempts=0
while password != user_password:
    print("Incorrect password, try again")
    password=input("Enter the password: ")
    attempts += 1
    if attempts >= 3:
        print("You have been locked out")
        break