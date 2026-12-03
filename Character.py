# This will holds My Object-Oriented Player and Enemy classes
import random


class Character:
    def __init__(self, name, hp, attack_power, inventory):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power
        self.inventory = inventory

    def is_alive(self):
        return self.hp > 0

    def attack(self, target):
        damage = random.randint(self.attack_power - 3, self.attack_power + 3)
        target.hp = max(0, target.hp - damage)
        print(f"{self.name} hits {target.name} for {damage} damage!")


class Enemy:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power

    def is_alive(self):
        return self.hp > 0

    def attack(self, target):
        damage = random.randint(self.attack_power - 2, self.attack_power + 2)
        target.hp = max(0, target.hp - damage)
        print(f"{self.name} hits {target.name} for {damage} damage!")