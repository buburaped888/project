import math

print("******************************")
print("*********About Circle*********")
print("******************************")

r = float(input("Input radius: "))
print(f'Radius is {r}')

c = 2 * math.pi * r
print(f'Circumference is {c:.4f}')

a = math.pi * r ** 2
print(f'Area is {a:.2f}')

y = float(input('Enter y for finding x: '))
print(f'y is {y:.4f}')

x = math.sqrt(r**2 - y**2)
print(f'x is -{x:.4f} and {x:.4f}')
print('******************************')