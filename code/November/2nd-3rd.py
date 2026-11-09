#notes
score=int(input("Enter your numaric grde: "))
if score >= 100:
    print("A+")
elif score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
elif score >= 60:
    print ("D")
else:
    print("YOU ARE FAILER")

temp=int(input("what is the temputure: "))
if temp >= 90:
    print("It is hot outside")
elif temp >= 45:
    print("Its Nice out")
else:
    print("its cold")

score=int(input("Enter your sore: "))
if score >= 1000:
    print("Plat")
elif score >= 500:
    print("Gold")
elif score >= 250:
    print("Silver")
else:
    print("Bronze")
coins=12
level=7
if coins >= 10 and level >= 10:
    print("You got a sword")
else:
    print("Get lost PEASANT NEVER COME HERE AGAIN")
age=int(input("how old are you: "))
height=int(input("how tall are you in IN.: "))
if age >= 14 and height >= 48:
    print("Get on")
else:
    print("Get Lost")

level=int(input("Enter level: "))
tokens=int(input("Enter tokens: "))
if tokens >= 20 and level >= 12:
    print("Welcome in")
else:
    print("Get lost PEASANT NEVER COME HERE AGAIN")
weather="snow"
weather=weather.capitalize()
if weather == "rain" or weather == "Snow":
    print("jacket")
else:
    print("no jacket")

has_key=True
if not has_key:
    print("go find it")
else:
    print("Leave")
game_over=False
if not game_over:
    print("Game is not over")
else:
    print("Game is over")
weather=input("Enter the weather: ")
temp=int(input("Enter the temperature: "))
if temp >= 80 and weather == "rain":
    print("shorts weather")
elif temp >= 50:    
    print("medium weather")
else:
    print("cold weather")
has_key=True
print(not has_key)
#==========================================================================================================
#easy
score=int(input("Enter your score: "))
if score >= 90:
    print("A")
elif score >= 80:
    print("B")
else:
    print("C or lower")

#==========================================================================================================
#medium
height=int(input("Enter your height in inches: "))
age=int(input("Enter your age: "))
if height >= 54 and age >= 12:
    print("You can ride the Mega coaster")
elif height >= 42 and age >= 8:
    print("You can ride the Twister")
else:
    print("Try the teacups")
#====================================================================================================================
#hard
weather=input("Enter the weather: ")
temp=int(input("Enter the temperature: "))
#questions^
if temp >= 80 and weather == "clear":
    print("shorts weather")
elif temp >= 50 and weather in ["cloudy", "clear"]:
    print("nice day")
else:
    print("Bad day for a picnic")
