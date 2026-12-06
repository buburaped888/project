number = []

while True:
    num = int(input("Enter number: "))
    if num < 0:
        break
    number.append(num)

if number:
    print(f"Minimum number is {min(number)}")
    print(f"Maximum number is {max(number)}")