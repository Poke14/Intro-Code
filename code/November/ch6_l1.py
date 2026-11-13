# #easy
# hype_word = "bulldozer"
# round=1    
# for i in range(1, 6):
#     print(f"Round {round} Hype {hype_word}")
#     round += 1
# #medium
# scores=[24,80,75,84,97]
# total=0
# for score in scores:
#     total = total + score
# print(f"total scores: {total}")
# average=total/len(scores)
# print(f"average score: {average}")
# #hard
coin_counts=[82,69,61,83,65,15,86,56]
for coin in range(len(coin_counts)):
    #average block
    total=0
    for coin in coin_counts:
        total = total + coin
    print(f"total coins: {total}")
    average=total/len(coin_counts)
    print(f"average coins: {average}")
    #limit gate
    under=0
    equal=0
    if coin <= 82:
        under += 1
    if coin == 82:
             equal+=1
    over= total - under
    #the print
    print(f"There are {over} over the coins limit, {under} under the limit and {equal} equal. The {total} total coins.")