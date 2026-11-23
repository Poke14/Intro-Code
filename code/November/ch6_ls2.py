#easy
count=9
while count >0:
    print(f"The count is {count}")
    count=count-1
print("Liftoff, orion")
#medium
total=0
count=0
test_scores=[]
user=1
while True:
    user=int(input("Enter a score(0 to end):"))
    if user == 0:
        break
    if user >= 1:
        test_scores.append(user)
        print("Added")
    count=count+1
    user=[]
for scores in test_scores:
    total= total +scores
print (total)
#hard
password=0
user_password="ghostbyte3"
attempts=0
while password != user_password:
    if attempts >= 3:
            print("You have been locked out")
            print("you computer will self destruct in T minus 5")
            count=5
            while count > 0:
                print(count)
                count -= 1
            print("self destructing")
            break
    password=input("Enter the password: ")
    if password == user_password:
        print("welcome")
        break
    attempts += 1
    print(f"you have used {attempts} of your 3")
    print("Incorrect password, try again")