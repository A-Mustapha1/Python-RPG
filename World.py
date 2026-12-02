# This will store rooms, descriptions, items, and exits using dictionaries

rooms = {
    "Dungeon": {
        "description": "You are in a dark, damp dungeon. you can barely see more than a few feet infront of you".capitalize(),
        "North": "Main_Hall"
    },
    "Main_Hall": {
        "description": "a long hallway that seems to go on forever. it hard to belive there isnt something waiting to ambush".capitalize(),
        "South": "Dungeon",
        "North": "Treasury"
    },
    "Treasury":{
        "description": "You are in a grand treasury filled with gold and jewels.".capitalize(),
        "South": "Main_Hall",
    }
    }
