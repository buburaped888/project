num = int(input('Enter number: '))
n = num
bi = ''

if n == 0:
    bi = '0'
else:
    while n > 0:
        bi = str(n % 2) + bi
        n //= 2
print(f'{num} is {bi} in base 2. ')