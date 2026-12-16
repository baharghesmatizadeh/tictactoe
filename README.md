# Tic Tac Toe


- ### How to Play:

  **Tic Tac Toe** is a two-player game. The goal is to get three marks in a row before the opponent does. One player uses **X** and the other uses **O**. The game begins with an empty 3×3 board. Both players take turns placing marks.
 
  Before starting, each player can type their name on the welcome screen. **X** player goes first. Then turns alternate. Click on a square to place a mark. You cannot click a square that already has a mark.
  

  The first player to align **three** marks horizontally, vertically or diagonally *wins* the game. When a player wins, that player’s name appears on the screen. The winning squares are highlighted. If all nine squares are filled and no player wins, the game ends in a *draw*. You can start a round by clicking Play Again or pressing the `R` key.

- ### How to Run

  To run the game, you need Python installed on your computer. You also need the Pygame library. Pygame creates the game window, graphics and controls. If you have not installed Pygame yet, open your terminal and run:

>`
    pip install pygame
  `


  Make sure that both Python files, `main.py` and `game_functions.py`, are in the folder. `Main.py` contains the game loop and handles player input. `Game_functions.py` contains the functions used for drawing the game and checking the winner.

Once everything is ready, open your terminal in the project folder. Run:

> `python main.py`

  That is all. The game window should open. You can type both players’ names. Start playing. Have fun!