num = int(input('Input number of Fibonacci number: '))
x = 0
y = 1
for i in range(num + 1):
    print(x, end=' ' if i == num else ', ')
    x, y = y, x + y