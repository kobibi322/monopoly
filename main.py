from create_game import create_player, roll_dice
from board import board


BONUS_START = 200
LEN_BOARD = 23


def game_manager(board):
    print("=== Monopoly ===")
    player_1 = create_player()
    player_2 = create_player()
    while player_1["balance"] >= 0 and player_2["balance"] >= 0:
        play_turn(player_1, player_2)
        if player_1["balance"] < 0:
            break
        play_turn(player_2, player_1)
        print(f"{player_1["name"]}'s balance: {player_1["balance"]} | {player_2["name"]}'s balance: {player_2["balance"]}")
    winner = player_2["name"] if player_1["balance"] < 0 else player_1["name"]
    print(f"{winner} win the game!!")
     
        
def play_turn(first, second):
    print(f"{first['name']}'s turn | Balance: {first['balance']} NIS | Place in board: {first['place']}")
    chose = input("Press Enter to roll ").strip()
    while chose != "":
        chose = input("Press Enter to roll ").strip()
    first_dice , second_dice = roll_dice(), roll_dice()
    first["place"] += first_dice + second_dice
    pass_start(first)
    print(f"{first_dice} + {second_dice} = {first_dice + second_dice} | Landed on: {board[first["place"]]['name']}")
    if board[first["place"]]['type'] == "tax":
        tax_place(first)      
    elif board[first["place"]]['type'] == "property":
        property_place(first, second, board)
       
            
def tax_place(player):
    print(f"You have to pay {board[player['place']]['amount']} NIS for landing on {board[player['place']]['name']}")
    player["balance"] -= board[player['place']]['amount']
    print(f"{player['name']}'s balance: {player['balance']} NIS")
       
       
def property_place(first, second, board):
    if board[first["place"]]["owner"] == None and first["balance"] >= board[first["place"]]['price']:
        next_move = input(f"Buy {board[first["place"]]['name']} for {board[first["place"]]['price']} NIS? [y/n]: ").strip()
        while next_move not in ["y", "n"]:
            next_move = input(f"Buy {board[first["place"]]['name']} for {board[first["place"]]['price']} NIS? [y/n]: ").strip()
        if next_move == "y":
            first["balance"] -= board[first["place"]]['price']
            board[first["place"]]['owner'] = first["name"]
            print(f"{first["name"]} bought {board[first["place"]]["name"]}!")
    elif board[first["place"]]["owner"] == second["name"]:
        first["balance"] -= board[first["place"]]['rent']
        second["balance"] += board[first["place"]]['rent']
        print(f"{first["name"]} paid {second["name"]} {board[first["place"]]["rent"]} NIS!")
    elif board[first["place"]]["owner"] == first["name"]:
        print("Landed on your property!")
                       

def pass_start(player):
    if player["place"] >= LEN_BOARD:
        player["balance"] += BONUS_START
        print("You got 200 NIS!")
        print(f"{player['name']}'s balance: {player['balance']} NIS")
        player["place"] -= LEN_BOARD
        
game_manager(board)