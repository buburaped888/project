counts = {}

while True:
    text = input("Enter string: ")
    if text == "end":
        break

    for ch in text.lower():
        if "a" <= ch <= "z":
            counts[ch] = counts.get(ch, 0) + 1

print("******************************")
print("*     Alphabet Counting      *")
print("******************************")

for ch in sorted(counts):
    print(f"{ch} {counts[ch]}")

print("******************************")