text = input('Enter 3 characters: ')
if len(text) != 3:
    print('word length is mismatched')
else:
    text = text.upper()
    text = text.translate(str.maketrans("ABCDEFGHIJKLMNOPQRSTUVWXYZ", "BCDEFGHIJKLMNOPQRSTUVWXYZA"))

print(f'Ciphertext is {text}')