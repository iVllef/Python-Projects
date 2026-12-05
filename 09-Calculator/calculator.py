import math


def add(num1, num2):
    return num1 + num2


def subtract(num1, num2):
    return num1 - num2


def multiply(num1, num2):
    return num1 * num2


def divide(num1, num2):
    return round(num1 / num2, 2)


def power(num1, num2):
    return num1 ** num2


def square_root(num1):
    if num1 < 0:
        return 'Cannot calculate square root of a negative number'

    return round(math.sqrt(num1), 2)


def percentage(num1, num2):
    return (num1 * num2) / 100


def is_empty(value):
    return not value.strip()


def calculator(num1, operator, num2=None):

    operators = {
        '+': add,
        '-': subtract,
        '*': multiply,
        '/': divide,
        '**': power,
        '%': percentage,
        'sqrt': square_root
    }

    if isinstance(num1, bool) or not isinstance(num1, (int, float)):
        return 'Invalid number'

    elif operator not in operators:
        return 'Invalid operator'

    operator = operators[operator]

    if num2 is None and operator != square_root:
        return 'Second number is required'

    elif operator == square_root:
        return operator(num1)

    elif isinstance(num2, bool) or not isinstance(num2, (int, float)):
        return 'Invalid number'

    try:
        return operator(num1, num2)

    except ZeroDivisionError:
        return 'Cannot divide by zero'

    except OverflowError:
        return 'Number is too large'


def main():

    while True:

        print('=' * 35)
        print('           CALCULATOR\n')

        print('Available Operators:\n')
        print('+    Addition')
        print('-    Subtraction')
        print('*    Multiplication')
        print('/    Division')
        print('**   Power')
        print('%    Percentage')
        print('sqrt Square Root')
        print('q    Quit')

        print('=' * 35)

        num1 = input('\nEnter first number: ')

        if is_empty(num1):
            print('Input cannot be empty')
            continue

        elif num1.strip().lower() == 'q':
            break

        try:
            num1 = float(num1.strip())

        except ValueError:
            print('Invalid number')
            continue

        operator = input('Enter operator: ')
        operator = operator.strip().lower()

        if is_empty(operator):
            print('Input cannot be empty')
            continue

        elif operator == 'q':
            break

        elif operator not in ['+', '-', '*', '/', '**', 'sqrt', '%']:
            print('Invalid operator')
            continue

        elif operator == 'sqrt':
            print(f'\nResult: {calculator(num1, operator)}')

        else:
            num2 = input('Enter second number: ')

            if is_empty(num2):
                print('Input cannot be empty')
                continue

            elif num2.strip().lower() == 'q':
                break

            try:
                num2 = float(num2.strip())

            except ValueError:
                print('Invalid number')
                continue

            print(f'\nResult: {calculator(num1, operator, num2)}')

        print('=' * 35)

        choice = input('Enter q to quit or press Enter to continue: ')

        if choice.strip().lower() == 'q':
            break


if __name__ == '__main__':
    main()