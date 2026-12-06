print('Welcome to FizzBuzz Game')

total = 0

while total <= 20:
    number = int(input('Enter number: '))

    if number % 3 == 0 and number % 5 == 0:
        word = 'FizzBuzz'
    elif number % 3 == 0:
        word = 'Fizz'
    elif number % 5 == 0:
        word = 'Buzz'
    else:
        word = 'NoFizzBuzz'

    total += number % len(word)

score = total % number

print(f'Your score: {score}')