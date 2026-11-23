# command = input("Enter a command(q to quit): ")
# while command != "q":
#     print(f"running {command}")
#     command = input("Enter a command(q to quit): ")
# print("You entered q, goodbye")
# while True:
#     answer=input("quit to leave: ")
#     if answer.lower() == "quit":
#         break
#     print(f"you said {answer}.")
# print("quiting...")
# count=0
# secret_num=7
# guess=int(input("Enter Number"))
# while guess != 7:
#     count +=1
#     if guess <= secret_num:
#         print (f"{guess} is to low")
#     elif guess >= secret_num:
#         print(f"{guess} to high")
    
# print(f"you guessed the secret number")
password=input("Enter the password: ")
user_password="Git_Gud141!"
attempts=0
while password != user_password:
    print("Incorrect password, try again")
    password=input("Enter the password: ")
    attempts += 1
    if password == user_password:
        print("welcome")
    if attempts >= 3:
        print("You have been locked out")
        print("you computer will self destruct in T minus 5")
        count=5
        while count > 0:
            print(count)
            count -= 1
        print("self destructing")
        break
