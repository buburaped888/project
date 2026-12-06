numbers = [int(x) for x in input('Enter 10 numbers: ').split()]
even_numbers = {x for x in numbers if x % 2 == 0}
print(f'Result is {even_numbers}')