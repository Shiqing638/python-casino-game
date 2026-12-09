## Project Description

Python Casino is a simple terminal-based game consisting of three mini-games:

1. **Dice Game:** The player guesses a number between 1 and 6.
2. **Rock Paper Scissors:** The player plays against the computer.
3. **Slot Machine:** Three random fruits are generated, and the result depends on how many fruits match.

## Game Rules

- The player starts with 100 virtual coins.
- The player must play all three games in a fixed order.
- Winning a game adds 10 coins.
- Losing a game subtracts 10 coins.
- A draw does not change the balance.
- After each game, the current balance is displayed.
- After all three games, the final result is displayed.

## Common Interface

Each game has a function without input parameters:

- `play_dice()`
- `play_rps()`
- `play_slots()`

Each function returns:

- `10` for a win
- `-10` for a loss
- `0` for a draw

The `main.py` file combines all three games, manages the player's balance and displays the final result.
