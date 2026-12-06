bracket = input('Bracket: ')
stack = []
pairs = {')':'(', ']':'[', '}':'{'}
is_valid = True

for i in bracket:
    if i in '([{':
        stack.append(i)
    elif i in ')]}':
        if not stack or stack.pop() != pairs[i]:
            is_valid = False
            break

if is_valid and len(stack) == 0:
    print('Equivalent')
else:
    print('Not Equivalent')


