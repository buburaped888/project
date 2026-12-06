a = input('Enter value in mm, cm, and m: ').strip()
target = input('Enter unit to convert in mm, cm, m: ').strip()
if a.endswith('cm'):
    num = float(a[:-2])
    s = 'cm'
elif a.endswith('mm'):
    num = float(a[:-2])
    s = 'mm'
elif a.endswith('m'):
    num = float(a[:-1])
    s = 'm'

to_meter = {'mm': 0.001, 'cm': 0.01, 'm': 1}
meter = num * to_meter[s]

from_meter = {'mm': 1000, 'cm': 100, 'm': 1}
result = meter * from_meter[target]

print(f'Value after unit conversion is {result}{target}')