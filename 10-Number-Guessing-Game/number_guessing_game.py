import random


def generate_number(start, end):
    return random.randint(start, end)


def get_guess():
    while True:
        try:
            guess = int(input('Enter a number: '))

            if 1 <= guess <= 100:
                return guess
            else:
                print('Enter a number between 1 and 100')

        except ValueError:
            print('Invalid input!')


def check_guess(guess, secret_number):
    if guess > secret_number:
        return 'Too high!'

    elif guess < secret_number:
        return 'Too low!'

    else:
        return 'You Win!!'


def play_game():
    secret_number = generate_number(1, 100)
    attempts = 0
    max_attempts = 7

    while True:
        guess = get_guess()
        attempts += 1

        result = check_guess(guess, secret_number)

        if result == 'You Win!!':
            print(result)
            print(f'You won in {attempts} attempts!')
            print('=' * 35)
            break

        else:
            print(result)

            remaining_attempts = max_attempts - attempts
            print(f'Remaining attempts: {remaining_attempts}')

        if attempts == max_attempts:
            print('Game Over!!')
            print(f'The secret number was {secret_number}')
            print('=' * 35)
            break


def play_again():
    while True:
        result = input('Do you want to play again? (y/n): ').strip().lower()

        if result == 'y':
            return True

        elif result == 'n':
            return False

        else:
            print('Enter y or n')


def main():
    print('=' * 35)
    print('            GUESS GAME\n')
    print('     Can You Guess The Number?\n')

    play_game()

    while True:
        play = play_again()

        if play:
            play_game()

        else:
            print('Good bye')
            break


if __name__ == '__main__':
    main()