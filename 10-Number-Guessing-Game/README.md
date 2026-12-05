# Number Guessing Game

A command-line number guessing game built with Python. Try to guess the randomly generated number between 1 and 100 within 7 attempts.

## Features

- Generate a random number between 1 and 100.
- Allow players up to 7 attempts.
- Provide hints when guesses are too high or too low.
- Display remaining attempts.
- Show the secret number when the player loses.
- Display the number of attempts used when the player wins.
- Ask the player to play again.
- Validate user inputs.

## Example Game Session

```text
===================================
            GUESS GAME

      Can You Guess The Number?

Enter a number: 50
Too high!
Remaining attempts: 6
Enter a number: 25
Too low!
Remaining attempts: 5
Enter a number: 37
Too high!
Remaining attempts: 4
Enter a number: 31
Too low!
Remaining attempts: 3
Enter a number: 34
You Win!!
You won in 5 attempts!
===================================
Do you want to play again? (y/n): n
Good bye
```

## Requirements

- Python 3.x

## Usage

Run the following command:

```bash
python number_guessing_game.py
```

Enter your guesses and try to find the secret number!

## Technologies

- Python
- Random module

## Author

iVllef

[GitHub Profile](https://github.com/iVllef)