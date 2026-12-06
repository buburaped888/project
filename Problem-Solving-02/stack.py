"""even_table = {
    0: "push",
    1: "pop",
    2: "pop",
    3: "head",
    4: "push",
    5: "close",
    6: "head",
    7: "push",
    8: "pop",
    9: "push",
    10: "pop",
    11: "close",
    12: "head",
}

odd_table = {
    0: "push",
    1: "push",
    2: "pop",
    3: "close",
    4: "pop",
    5: "push",
    6: "push",
    7: "head",
    8: "push",
    9: "push",
    10: "push",
    11: "head",
    12: "close",
}

stack = []

while True:
    try:
        raw = input("Enter number: ").strip()
        if not raw:
            continue
        number = int(raw)
    except EOFError:
        break

    if number == 102:
        op = "head"
    elif number % 2 == 0:
        xnumber = number ^ (number << 2)
        op = even_table[xnumber % 13]
    else:
        xnumber = number ^ (number >> 3)
        op = odd_table[xnumber % 13]

    if op == "push":
        stack.append(number)
        print(f"Push: {number}")
        print(f"Stack: {stack}")
    elif op == "pop":
        if not stack:
            print("Stack is empty.")
        else:
            print(f"Pop: {stack.pop()}")
        print(f"Stack: {stack}")
    elif op == "head":
        if not stack:
            print("Stack is empty.")
        else:
            print(f"Head: {stack[-1]}")
        print(f"Stack: {stack}")
    elif op == "close":
        print("Close")
        print(f"Stack: {stack}")
        print("End of program, Bye!")
        break"""







even_table = {
    0: "push",
    1: "pop",
    2: "pop",
    3: "head",
    4: "push",
    5: "close",
    6: "head",
    7: "push",
    8: "pop",
    9: "push",
    10: "pop",
    11: "close",
    12: "head",
}

odd_table = {
    0: "push",
    1: "close",
    2: "pop",
    3: "head",
    4: "pop",
    5: "pop",
    6: "push",
    7: "push",
    8: "pop",
    9: "push",
    10: "push",
    11: "head",
    12: "close",
}

stack = []

while True:
    try:
        raw = input("Enter number: ")
    except EOFError:
        break

    raw = raw.strip()
    if raw == "":
        continue

    try:
        number = int(raw)
    except ValueError:
        continue

    if number % 2 == 0:
        xnumber = number ^ (number << 2)
        operation = even_table[xnumber % 13]
    else:
        xnumber = number ^ (number << 3)
        operation = odd_table[xnumber % 13]

    if operation == "push":
        stack.append(number)
        print(f"Push: {number}")

    elif operation == "pop":
        if stack:
            print(f"Pop: {stack.pop()}")
        else:
            print("Stack is empty.")

    elif operation == "head":
        if stack:
            print(f"Head: {stack[-1]}")
        else:
            print("Stack is empty.")

    elif operation == "close":
        print("Close")
        print(f"Stack: {stack}")
        print("End of program, Bye!")
        break

    print(f"Stack: {stack}")