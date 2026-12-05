def convert_length(value, from_unit, to_unit):

    if not isinstance(value, (int, float)) or isinstance(value, bool):
        return 'Invalid value'

    if not isinstance(from_unit, str) or not isinstance(to_unit, str):
        return 'Unit must be valid'

    if value < 0:
        return 'Value cannot be negative'

    from_unit = from_unit.strip().lower()
    to_unit = to_unit.strip().lower()

    to_meters = {
        'km': 1000,
        'm': 1,
        'cm': 0.01,
        'mm': 0.001
    }

    units = {
        'km': 0.001,
        'm': 1,
        'cm': 100,
        'mm': 1000
    }

    try:
        meters = value * to_meters[from_unit]
        converted_value = meters * units[to_unit]

    except KeyError:
        return 'Invalid unit'

    return converted_value


def convert_weight(value, from_unit, to_unit):

    if not isinstance(value, (int, float)) or isinstance(value, bool):
        return 'Invalid value'

    if not isinstance(from_unit, str) or not isinstance(to_unit, str):
        return 'Unit must be valid'

    if value < 0:
        return 'Value cannot be negative'

    from_unit = from_unit.strip().lower()
    to_unit = to_unit.strip().lower()

    to_grams = {
        'kg': 1000,
        'g': 1,
        'mg': 0.001,
        'lb': 453.592
    }

    units = {
        'kg': 0.001,
        'g': 1,
        'mg': 1000,
        'lb': 0.00220462
    }

    try:
        grams = value * to_grams[from_unit]
        converted_value = grams * units[to_unit]

    except KeyError:
        return 'Invalid unit'

    return converted_value


def convert_temperature(value, from_unit, to_unit):

    if not isinstance(value, (int, float)) or isinstance(value, bool):
        return 'Invalid value'

    if not isinstance(from_unit, str) or not isinstance(to_unit, str):
        return 'Unit must be valid'

    from_unit = from_unit.strip().lower()
    to_unit = to_unit.strip().lower()

    if from_unit == 'f':

        if value < -459.67:
            return 'Temperature is below absolute zero'

        celsius = (value - 32) / 1.8

    elif from_unit == 'c':

        if value < -273.15:
            return 'Temperature is below absolute zero'

        celsius = value

    elif from_unit == 'k':

        if value < 0:
            return 'Kelvin cannot be negative'

        celsius = value - 273.15

    else:
        return 'Invalid unit'

    units = {
        'f': (celsius * 1.8) + 32,
        'c': celsius,
        'k': celsius + 273.15
    }

    try:
        converted_unit = units[to_unit]

    except KeyError:
        return 'Invalid unit'

    return converted_unit



def main():

    converters = {
        '1': convert_length,
        '2': convert_weight,
        '3': convert_temperature
    }

    units = {
        '1': 'km, m, cm, mm',
        '2': 'kg, g, mg, lb',
        '3': 'c, f, k'
    }

    while True:

        print('=' * 35)
        print('          UNIT CONVERTER\n')

        print('1. Length Conversion')
        print('2. Weight Conversion')
        print('3. Temperature Conversion')
        print('4. Exit')

        print('=' * 35)

        convert = input('Choose an option (1-4): ').strip()

        if convert == '4':
            print('\nGoodbye!')
            break

        if convert not in converters:
            print('\nInvalid option! Please try again.\n')
            continue


        try:
            value = float(input('Enter the value to convert: '))

        except ValueError:
            print('\nInvalid value!\n')
            continue
        print(f'\nAvailable units: {units[convert]}\n')
        from_unit = input('Enter the source unit: ')
        to_unit = input('Enter the target unit: ')

        result = converters[convert](value, from_unit, to_unit)

        print(f'\nConversion Result: {result}\n')


if __name__ == '__main__':
    main()
