import math
print('******************************')
print('********About Triangle********')
print('******************************')
a = float(input('Enter a-side long (cm): '))
b = float(input('Enter b-side long (cm): '))

angle_a = math.degrees(math.atan(a/b))
angle_b = math.degrees(math.atan(b/a))

c = math.hypot(a, b)

print(f'A angle is {angle_a:.4f}\nB angle is {angle_b:.4f}\nc-side is {c:.4f} cm')
print('******************************')