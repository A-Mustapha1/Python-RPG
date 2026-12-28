#This will run the main game loop and handles player input
from Character import Character, Enemy
from World import rooms
import random 
run = True
Gameloop = True
current_room = "Main_Hall"
battle = False

name = input("Enter your character's name: ")
player = Character(name, 100, 15, [])
enemy = Enemy("Goblin", 40, 8)

while run:
    while Gameloop:
        



        #Prints current location and description
        print(f"\n--- {current_room} ---")
        print(rooms[current_room]["description"])

        #Shows available exits
        exits = [key for key in rooms[current_room] if key != "description"]
        print("Exits:", ", ".join(exits))

        #Ask for input and cleans it up
        command = input("\nWhere do you want to go? (or type 'quit'): ").strip().capitalize()

        #Exit game mechanic
        if command == "quit":
            print("Thanks for playing!")
            run = False

        elif command in exits:
            current_room = rooms[current_room][command]
        else:
            print("You can't go that way!")

        #Creating the initiator of win condition for the player
        if current_room == "Treasury":
            print("In the corner of your eye you spot the the glint of light reflexting of a key")
            Choice = input("Do you want to pick up the key? (yes/no): ").strip().lower()
            if Choice == "yes":
                player.inventory.append("key")
                print("You picked up the key!, You can now go back to the entrance and unlock the door to escape the dungeon! ")
            else:
                print("you ignore the key.this might be a mistake later on")

        if current_room == "Main_Hall" and "key" in player.inventory:
            print("You have the key! You can now unlock the door and escape the dungeon!")
            Choice = input("Do you want to unlock the door and escape? (yes/no): ").strip().lower()
            if Choice == "yes":
                print("You unlocked the door and escaped the dungeon! Congratulations, you win!")
                run = False
            else:
                print("You decide to stay in the dungeon a bit longer. Be careful!")

        #if the player enters the dungeon it starts battle with a goblin
        if current_room == "Dungeon":
            print("You have entered the dungeon and a goblin appears!")
            battle = True
            while battle:
                if player.is_alive() and enemy.is_alive():
                    action = input("Do you want to (attack) or (run)? ").strip().lower()
                    if action == "attack":
                        player.attack(enemy)
                        if enemy.is_alive():
                            enemy.attack(player)
                        else:
                            print(f"{enemy.name} has been defeated!")
                            battle = False
                    elif action == "run":
                        print("You run back to the Main Hall.")
                        current_room = "Main_Hall"
                        battle = False
                    else:
                        print("Invalid action. Please choose 'attack' or 'run'.")
                else:
                    if not player.is_alive():
                        print("You have been defeated! Game Over.")
                        run = False
                        break
                    elif not enemy.is_alive():
                        print(f"You have defeated the {enemy.name}!")
                        battle = False
