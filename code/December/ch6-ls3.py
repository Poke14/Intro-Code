#easy
while True:
    command=input("flex or quit: ")
    if command=="flex":
        for i in range(3):
            print("Hype, rampage!")
    elif command=="quit":
        print("Goodbye!")
        break
    else:
        print("invalid command")

#medium
songs=["Paper Moon", "Solar Flare", "Costal Drive"]
while True:
    n=0
    command=input("add, show, or quit: ")
    command=command.lower()
    if command=="add":
        add=input("enter song to add: ")
        songs.append(add)
        print(f"Added {add}")
    elif command=="show":
        for i in songs:
            n+=1
            print(f"{n}. {i}")
    elif command=="quit":
         print(f"There are {len(songs)} songs, in the list")
         break
    else:
         print("Unkown Command")


#hard
items=["sunscreen","flashlight","hiking boots"]
count=0
while True:
    n=0
    command=input("add, show, remove, delete, or quit: ")
    command=command.lower()
    #prevent acident user error^
    if command=="add":
        add=input("enter item to add: ")
        items.append(add)
        print(f"added {add}")
    elif command=="show":
        for i in items:
            n+=1
            print(f"{n}. {i}")
    elif command=="delete":
        delete=int(input("Enter number to remove: "))
        if delete>=1 and delete<=len(items):
            delete=delete-1
            items.pop(delete)
            print(f"deleted {delete}")
        else:
            print("invalid")
    elif command=="remove":
        remove=input("enter item to remove: ")
        if remove in items:
            items.remove(remove)
            print(f"removed {remove}")
        else:
            print("not in list")
    elif command=="quit":
        print(f"{count} commands were used")
        break
    else:
        print("invalid")
    count+=1
