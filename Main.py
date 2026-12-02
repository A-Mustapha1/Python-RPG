#This will run the main game loop and handles player input
from Character import Character
from World import rooms

current_room = "Main_Hall"

name = input("Enter your character's name: ")
while True:

    player = Character(name, 100, 15, [])



    #Prints current location and description
    print(f"\n--- {current_room} ---")
    print(rooms[current_room]["description"])

    #Shows available exits
    exits = [key for key in rooms[current_room] if key != "description"]
    print("Exits:", ", ".join(exits))

    #Ask for input and clean it up
    command = input("\nWhere do you want to go? (or type 'quit'): ").strip()

    #Exit game mechanic
    if command == "quit":
        print("Thanks for playing!")
        break
    elif command in exits:
        current_room = rooms[current_room][command]
    else:
        print("You can't go that way!")

    # Creating a win condition for the player
    if current_room == "Treasury":
        print("In the corner of your eye you spot the the glint of light reflexting of a key")
        Choice = input("Do you want to pick up the key? (yes/no): ").strip().lower()
        if Choice == "yes":
            player.inventory.append("key")
            print("You picked up the key!")
        else:
            print("you ignore the key.")
