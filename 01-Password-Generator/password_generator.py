
import string
import secrets


def generate_password(
    length,
    include_letters=True,
    include_digits=True,
    include_symbols=True
):
    password_chars = []

    if not isinstance(length, int) or isinstance(length, bool):
        return 'Length must be a positive integer'

    if length <= 0:
        return 'Password length must be greater than zero'

    characters = ''

    if (
        not isinstance(include_letters, bool)
        or not isinstance(include_digits, bool)
        or not isinstance(include_symbols, bool)
    ):
        return 'Options must be boolean values'

    if include_letters:
        characters += string.ascii_uppercase + string.ascii_lowercase
        password_chars.append(
            secrets.choice(string.ascii_lowercase + string.ascii_uppercase)
        )

    if include_digits:
        characters += string.digits
        password_chars.append(secrets.choice(string.digits))

    if include_symbols:
        characters += string.punctuation
        password_chars.append(secrets.choice(string.punctuation))

    if not characters:
        return 'At least one character type must be selected'

    if length < len(password_chars):
        return 'Password length is too short for selected options'

    for _ in range(length - len(password_chars)):
        password_chars.append(secrets.choice(characters))

    secrets.SystemRandom().shuffle(password_chars)

    return ''.join(password_chars)


def get_option(message):
    while True:
        answer = input(message).lower().strip()

        if answer == 'y':
            return True
        elif answer == 'n':
            return False
        else:
            print('Invalid choice. Enter y or n.')


def main():
    while True:
        print('\n' + '=' * 35)
        print('       PASSWORD GENERATOR\n')
        print('1. Generate Password')
        print('2. Exit')
        print('=' * 35)

        choice = input('Choose an option (1-2): ').strip()

        if choice == '1':
            try:
                length = int(input('Enter password length: '))
            except ValueError:
                print('Length must be a positive integer')
                continue

            include_letters = get_option('Include letters? (y/n): ')
            include_digits = get_option('Include digits? (y/n): ')
            include_symbols = get_option('Include symbols? (y/n): ')

            password = generate_password(
                length,
                include_letters,
                include_digits,
                include_symbols
            )

            print(f'\nGenerated Password: {password}')
            input('\nPress Enter to continue...')

        elif choice == '2':
            print('Goodbye!')
            break

        else:
            print('Invalid choice')


if __name__ == '__main__':
    main()
