num = int(input('Enter number: '))
if num < 0:
    print(f'Cannot get {num}!')
elif num == 0:
    print(f'{num}! = 1')
else:
    fac = 1
    for i in range(1, num + 1):
        fac = fac * i
    print(f'{num}! = {fac}')