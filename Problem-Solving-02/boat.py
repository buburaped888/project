raw = input("People: ").replace(",", " ").split()
people = sorted(int(x) for x in raw)
limit = int(input("Limit: "))

boats = 0
while people:
    heavy = people.pop()
    if heavy > limit:
        continue
    if people and people[0] + heavy <= limit:
        people.pop(0)
    boats += 1

print(f"Boat: {boats}")