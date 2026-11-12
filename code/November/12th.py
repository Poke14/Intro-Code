rounds=int(input("How many rounds? "))
for round in range(1, rounds + 1):
    print(f"Round {round}")

total=0
for number in range(1, 6):
    total = total + number
print(total)

scores=[71, 85, 51, 93, 57]
passed=0
total=0
for score in scores:
    total = total + score
print(f"total scores: {total}")
average=total/len(scores)
print(f"average score: {average}")


for score in scores:
    if score >= average:
        passed = passed + 1
print(f"Number of students who passed: {passed}")
prices=[5, 8, 12, 15]
total=0
for price in prices:
    total = total + price
print(total)
average=total/len(prices)
print(f"average: {average}")
day=int(input("Enter how many days: "))
for i in range(1, day + 1):
    print(f"do {i} push-ups")