# Connect Four

A two-player Connect Four game with a graphical interface built using Python and Tkinter.

## How to Play

Players take turns dropping pieces into a 7-column, 6-row grid by clicking the yellow buttons at the top of each column. The first player to connect four pieces in a row — horizontally, vertically, or diagonally — wins.

- **Player 1** — red
- **Player 2** — green

The board resets automatically after a win or a draw.

## Requirements

- Python 3.x
- Tkinter (included in the standard library)

## Running the Game

```bash
python connect_four_graphical_interface.py
```

## Project Structure

```
connect_four_graphical_interface.py
```

| Function | Purpose |
|---|---|
| `create_matrix` | Initialises the game board as a 2D list |
| `place_player_choice` | Drops a piece into the lowest available row in a column |
| `is_winner` | Checks all four win directions after each move |
| `is_vertical_win` | Checks for four in a column |
| `is_horizontal_win` | Checks for four in a row |
| `is_right_diagonal_win` | Checks for four on the right diagonal |
| `is_left_diagonal_win` | Checks for four on the left diagonal |
| `update_ui` | Colors the clicked cell |
| `reset_game` | Clears the board after a game ends |
| `handle_click` | Orchestrates a turn: place piece, check win, check draw, switch player |
| `create_gui` | Builds the Tkinter window, grid, and buttons |
| `start_game` | Entry point |

## Features

- Win detection in all four directions
- Draw detection when the board is full
- Invalid move handling (full column) with an error dialog
- Automatic board reset after each game
