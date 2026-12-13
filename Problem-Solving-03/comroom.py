n = int(input('Group: '))

group = []
for i in range(1, n + 1):
    start, end = map(int, input(f'Group {i}: ').split())
    group.append((start, end))

group.sort(key=lambda x: (x[1], x[0]))

selected = []
last_end = -1

for start, end in group:
    if start >= last_end:
        selected.append((start, end))
        last_end = end

print(f'Maximum group: {len(selected)}')
print(f'Time:', *selected)