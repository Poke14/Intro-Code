#____________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________
# #easy
# #use brackets to have multiple things for a list
# foods=["Pizza", "Alfrado", "Spaghetti Cacio e Pepe", "Osso Buco"]
# print(f"{', '.join(foods)}")

# #medium
# songs=["Ordinary", "Bloodline", "Eternity", "Chasing Shadows"]
# print(f"Current Songs: {', '.join(songs)}")
# user_add=input("Song add ")
# #do .insert instead of .append so it is the start and not at the end
# songs.insert(0, user_add)
# print(f"Current Songs: {', '.join(songs)}")

# #hard
# #use no quotes so they are treated as int
# steps_per_day=[3200, 2500, 4152, 2573, 4126]
# #use int() so you only need to do it once
# steps_today=int(input("Steps today: "))
# steps_per_day.append(steps_today)
# print(f"Your steps for the past 6 days high to lowest{sorted(steps_per_day, reverse=True)}")

#____________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________
# #snack code
# snacks=["chips", "salsa", "queso"]
# print(snacks)
# print(len(snacks))
# new_snack=input("Add a snack of your choice:")
# snacks.append(new_snack)
# print(snacks)
# print(f"snack list:{snacks}")
# print(f"You have {len(snacks)} snacks")
# print(f"You have {snacks} and has {len(snacks)} snacks")

# #game code
# games=["TLoz", "Minecraft", "Roblox", "Rocket League"]
# print(games)
# print(len(games))
# choice_game=input("Pick a game: ")
# games.append(choice_game)
# print(games)
# print(len(games))
# print(f"game list:{games}")
# print(f"you have {len(games)} games.")
# print(f"You have {games} and has {len(games)} games")









# username=input("Enter Username: ")
# print(f"your username is {len(username)} long")
# #use len() to print the character length
# f_name = input("what is your first name traveler ")
# l_name = input("what is your last name traveler ")
# print(f"Your initials are {f_name[0].capitalize()}{l_name[0].capitalize()}")
# print(f"Your full name is {f_name.upper()} {l_name.upper()} ")
# print(f"The first 3 letters of your first name are {f_name[0:3]}")
# hard_first_name=input("What is your first name ")
# hard_last_name=input("What is your last name ")
# hard_favorite_game=input("What is your favorite game ")
# print(f"A gamer tag for you is {hard_favorite_game[0:4].capitalize()}{hard_first_name[0:3].capitalize()}{len(hard_last_name[0:9])}{len(hard_first_name[0:9])}{len(hard_favorite_game[0:9])}")
# # # username = "gamer sent"
# # # print(username)
# # # print(len(username))
# # # print(username[6:10])
# # # shout = "larp"
# # # print(shout.upper( ))
# # # print(shout.lower( ))
# # # print(shout.replace())