import time
from tic_tac_toe import TicTacToe

toe = TicTacToe()

game_finished = False
while not game_finished:

    if toe.win_game():
        print(toe.win_game())
        game_finished = True
    else:
        print(toe.game_board(number=toe.slot_select(), letter=toe.player_letter))

        if toe.win_game():
            print(toe.win_game())
            game_finished = True
        else:
            print("The bot is making its selection...\n")
            time.sleep(2)
            print(toe.game_board(*toe.bot_player()))
