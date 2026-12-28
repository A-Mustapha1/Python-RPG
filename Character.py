# This will holds My Object-Oriented Player and Enemy classes
import random

# Player class that contains all player bassed actions and attributes
class Character:
    # initializes the player with a name, health points, attack power, and an inventory
    def __init__(self, name, hp, attack_power, inventory):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power
        self.inventory = inventory
        
# checks if the player is alive by checking if their health points are greater than 0
    def is_alive(self):
        return self.hp > 0
    
# attacks the target and calculates damage based on the player's attack power
    def attack(self, target):
        damage = random.randint(self.attack_power - 3, self.attack_power + 3)
        target.hp = max(0, target.hp - damage)
        print(f"{self.name} hits {target.name} for {damage} damage!")

# Enemy class that contains all enemy based actions and attributes
class Enemy:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power

# checks if the enemy is alive by checking if their health points are greater than 0
    def is_alive(self):
        return self.hp > 0
    
# attacks the target and calculates damage based on the enemy's attack power
    def attack(self, target):
        damage = random.randint(self.attack_power - 2, self.attack_power + 2)
        target.hp = max(0, target.hp - damage)
        print(f"{self.name} hits {target.name} for {damage} damage!")