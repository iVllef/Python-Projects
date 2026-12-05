import random


def generate_guess(start, end):
    return random.randint(start, end)


def get_feedback():
    answers = ['yes', 'low', 'up']

    while True:
        answer = input(
            'Is my guess correct, too low, or too high? (yes/low/up): '
        ).strip().lower()

        if answer in answers:
            return answer

        else:
            print('Enter yes/low/up')


def play_game():
    start = 1
    end = 100
    attempts = 0

    while True:

        if end < start:
            print('Your answers are inconsistent!')
            break

        guess = generate_guess(start, end)
        print(f'\n{guess}\n')

        attempts += 1
        answer = get_feedback()

        if answer == 'low':
            end = guess - 1

        elif answer == 'up':
            start = guess + 1

        else:
            print('\nI guessed it! 🎉')
            print(f'I guessed your number in {attempts} attempts!')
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
    while True:
        print('=' * 35)
        print('        REVERSE GUESS GAME\n')
        print('    Do you think I can guess it?\n')

        input('Choose a number between 1 and 100 in your mind, then press Enter to start...')

        print('\nLet me guess your number!\n')

        play_game()

        while True:
            play = play_again()

            if play:
                break

            else:
                print('Good bye')
                return


if __name__ == '__main__':
    main()