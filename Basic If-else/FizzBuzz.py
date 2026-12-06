a = int(input(f'Enter number: '))
if a % 3 == 0 and a % 5 == 0:
    print(f'The number is {a}\nFizzBuzz')
elif a % 3 == 0:
    print(f'The number is {a}\nFizz')
elif a % 5 == 0:
    print(f'The number is {a}\nBuzz')
else:
    print(f'The number is {a}')