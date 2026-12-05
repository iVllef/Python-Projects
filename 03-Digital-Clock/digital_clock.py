import time
from datetime import datetime


print('=' * 35)
print('          DIGITAL CLOCK')

try:
    while True:
        digital_clock = datetime.now()
        digital_clock = digital_clock.strftime('%H:%M:%S')

        print(f"{'=' * 11} {digital_clock} {'=' * 14}", end='\r')

        time.sleep(1)

except KeyboardInterrupt:
    print('\nClock stopped')
