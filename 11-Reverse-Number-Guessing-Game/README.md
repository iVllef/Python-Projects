# Reverse Number Guessing Game

A command-line guessing game built with Python. Think of a number between 1 and 100, and let the computer try to guess it using your feedback.

## Features

- Generate random guesses within the possible number range.
- Ask the player to think of a number between 1 and 100.
- Receive feedback through three options: `yes`, `low`, and `up`.
- Adjust the guessing range based on player feedback.
- Detect inconsistent answers.
- Count the number of attempts.
- Display the total attempts when the computer guesses correctly.
- Allow the player to play again.

## Example Game Session

```text
===================================
        REVERSE GUESS GAME

    Do you think I can guess it?

Choose a number between 1 and 100 in your mind, then press Enter to start...

Let me guess your number!

50

Is my guess correct, too low, or too high? (yes/low/up): low

75

Is my guess correct, too low, or too high? (yes/low/up): up

62

Is my guess correct, too low, or too high? (yes/low/up): yes

I guessed it! 🎉
I guessed your number in 3 attempts!
===================================
Do you want to play again? (y/n): n
Good bye
```

## Requirements

- Python 3.x

## Usage

Run the following command:

```bash
python reverse_number_guessing_game.py
```

Think of a number between 1 and 100, then follow the instructions and give feedback to help the computer guess it.

## Technologies

- Python
- Random module

## Author

iVllef

[GitHub Profile](https://github.com/iVllef)