#This will run the main game loop and handles player input
from Character import Character, Enemy
from World import rooms
run = True
Gameloop = True
current_room = "Main_Hall"
battle = False

name = input("Enter your character's name: ")
while run:
    while Gameloop:
        player = Character(name, 100, 15, [])
        enemy = Enemy("Goblin", 40, 8)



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

        #Creating a win condition for the player
        if current_room == "Treasury":
            print("In the corner of your eye you spot the the glint of light reflexting of a key")
            Choice = input("Do you want to pick up the key? (yes/no): ").strip().lower()
            if Choice == "yes":
                player.inventory.append("key")
                print("You picked up the key!")
            else:
                print("you ignore the key.")

        #if the player enters the dngeon it starta battle with a goblin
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
                        Gameloop = False
                        break
                    elif not enemy.is_alive():
                        print(f"You have defeated the {enemy.name}!")
                        battle = False
