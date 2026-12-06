number = input('Enter numbers: ').split()
total = 0

for i in number:
    num = int(i)
    if num % 2 == 0:
        total = total + num
print(f'Total: {total}')
