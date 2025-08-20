import json
import random

class TicTacToe():
    def __init__(self):
        with open("tac_toe.json", "r") as file:
            self.data = json.load(file)
        self.welcome()
        self.letter_player = input("Select a letter: X or O: ").upper()
        self.player_letter = self.select_x_o(self.letter_player)

    def welcome(self):
        print("Welcome to Tic Tac Toe!\n")
        print("   |   |   \n-----------\n   |   |   \n-----------\n   |   |   \n")

    def select_x_o(self, select_letter):
        while select_letter != "X" and select_letter != "O":
            print("Invalid letter, try again.")
            select_letter = input("Select a letter: X or O: ").upper()
        return select_letter

    def slot_select(self):
        while True:
            try:
                select_slot = int(input("Select a slot(1-9): "))
                if 1 <= select_slot <= 9:
                    if self.data[str(select_slot)] != "   ":
                        print("This box is full. Please enter a different number.")
                    else:
                        return select_slot
                else:
                    print("Invalid slot number")
            except ValueError:
                print("Enter a digit from 1 to 9, please.")

    def game_board(self, number, letter):
        self.data[str(number)] = f" {letter} "
        return (f"{self.data['1']}|{self.data['2']}|{self.data['3']}\n"
                "-----------\n"
                f"{self.data['4']}|{self.data['5']}|{self.data['6']}\n"
                "-----------\n"
                f"{self.data['7']}|{self.data['8']}|{self.data['9']}\n")

    def bot_player(self):
        number_list = [1,2,3,4,5,6,7,8,9]
        empty_list = [i for i in number_list if self.data[str(i)] == "   "]
        number = random.choice(empty_list)
        letter = "O" if self.player_letter == "X" else "X"
        return number, letter

    def win_game(self):
        lines = [
            [1, 2, 3], [4, 5, 6], [7, 8, 9],
            [1, 4, 7], [2, 5, 8], [3, 6, 9],
            [1, 5, 9], [3, 5, 7]
        ]

        for line in lines:
            if all(self.data[str(i)] == self.data['X'] for i in line):
                if self.player_letter == "X":
                    return f"Congratulations, you won!"
                else:
                    return f"Sorry, the bot player won!"

            if all(self.data[str(i)] == self.data['O'] for i in line):
                if self.player_letter == "O":
                    return f"Congratulations, you won!"
                else:
                    return f"Sorry, the bot player won!"

        if all(self.data[str(i)] != "   " for i in range(1, 10)):
            return "Draw!"

        return None
