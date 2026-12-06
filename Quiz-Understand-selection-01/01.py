a = int(input('Enter computer status code: '))
b = (a // 10) % 3
if b == 0:
    print('Complete')
elif b == 1:
    print('Waiting')
else:
    print('Error')