from random import randint


def create_player():
    name = input("Enter name: ").strip().capitalize()
    return {"name": name, "balance": 1500, "place": 0}


def roll_dice():
    return randint(1, 6)
     
