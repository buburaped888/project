i = int(input("Enter number i: "))
j = int(input("Enter number j: "))
magic = int(input("Enter magic number: "))

count = 0
for x in range(i + 1):
    for y in range(j + 1):
        if (x * 10 + y) % magic == 0:
            count += 1

print(f"Found {count} magic numbers")