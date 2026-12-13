print("Fireworks Counter")

fireworks = {}

while True:
    raw = input("Enter color code: ").strip()
    if raw == "END":
        break

    
    letters = "".join(ch for ch in raw if ch.isalpha())
    digits = "".join(ch for ch in raw if ch.isdigit())

    
    code = "".join(sorted(letters))
    count = int(digits)

    
    fireworks[code] = fireworks.get(code, 0) + count
    print(f"{code:<6}->{fireworks[code]:>11}")

print()
print("Fireworks Statistic")
for code in sorted(fireworks):
    print(f"{code:<6}->{fireworks[code]:>11}")

