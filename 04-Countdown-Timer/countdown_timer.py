import time


while True:
    print('=' * 35)
    print('         COUNTDOWN TIMER\n')

    try:
        timer = int(input('Enter time: '))

        if timer > 0:
            minute, second = divmod(timer, 60)
            hour, minute = divmod(minute, 60)
            break
        else:
            print('Time must be greater than zero')

    except ValueError:
        print('Enter valid time')


try:
    while True:
        print(
            f"{'=' * 13}{hour:02d}:{minute:02d}:{second:02d}{'=' * 14}",
            end='\r'
        )

        if hour == 0 and minute == 0 and second == 0:
            print('\n', '*' * 11, "Time's up!", '*' * 10)
            break

        if second == 0:
            if minute == 0:
                hour -= 1
                minute = 59
            else:
                minute -= 1

            second = 59

        else:
            second -= 1

        time.sleep(1)

except KeyboardInterrupt:
    print('\nTimer Stopped!!')
