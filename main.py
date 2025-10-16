# 1. Fix the reset_board function so that it resets 
# the board to its original blank state

# 2. Fix the check_win function so that it checks all possible win conditions

# 3. Fix the test_check_win function to check our work

from game import TicTacToeGame
from player import Player, AIRandomPlayer, PeakAheadAIPlayer

def main():
  game = TicTacToeGame()
  players = [
     Player("X"),
     PeakAheadAIPlayer("O")
  ]

  print(game.welcome)
  game.reset_board()
  game.print_board()
  while True:
    for player in players:
      # print("input next move in col, row (Ex: 1,0)")
        row, col = player.get_move(game)

        game.mark_board(player.mark, row, col)
        game.print_board()
        if game.check_win(player.mark):
            #print("---------------------")
            print(f"Player {player.mark} Wins")
           # print("---------------------")
            print("Let's play again")
            game.reset_board()
            break
        if game.check_tie():
           print("---------------")
           print("Cat's game! No one wins!")
           print("Let's play again!")
           game.reset_board()
           break


main()