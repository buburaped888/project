path = input('Path: ')

x, y = 0, 0
locations = []

for step in path:
    if step == '^':
        y = y + 1
    elif step == 'v':
        y = y - 1
    elif step == '>':
        x = x + 1
    elif step == '<':
        x = x - 1
    elif step == 'x':
        locations.append(f'({x}, {y})')

if len(locations) == 0:
    print('Not Found')
elif len(locations) == 1:
    print(f'Locations: {locations[0]}')
else:
    print(f"Locations: {' '.join(locations)}")