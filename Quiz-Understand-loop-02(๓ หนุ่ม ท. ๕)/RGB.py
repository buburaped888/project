r, g, b, = [int(x) for x in input('RGB: ').split(',')]

if not (0 <= r <= 255 and 0 <= g <= 255 and 0 <= b <= 255):
    print('Value Out of Range')
elif g - ((r + b) / 2) > 30:
    print('Green')
else:
    print('Not Green')

