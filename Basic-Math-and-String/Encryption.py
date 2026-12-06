a = (input('Enter 5 characters: ')).strip()[:5].lower()
b = str.maketrans('abcdefghijklmnopqrstuvwxyz', 'zyxwvutsrqponmlkjihgfedcba')
c = a.translate(b)
print(f'Encryption is {c}')