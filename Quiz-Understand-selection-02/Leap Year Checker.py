Year = int(input('Year: '))

if (Year % 4 == 0 and Year % 100 != 0) or (Year % 400 == 0):
    print(f'{Year} is a Leap Year.')
else:
    print(f'{Year} is not a Leap Year.')