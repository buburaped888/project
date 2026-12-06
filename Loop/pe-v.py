rows = int(input('Enter the number of rows: '))
symbol = input('Enter print symbol: ')
for i in range(rows, 0, -1):
    print(' ' * (rows - i) + symbol * (2 * i - 1))