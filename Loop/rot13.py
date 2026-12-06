print("Select 2 options")
print(" - 1 encrypt with ROT 13")
print(" - 2 decrypt with ROT 13\n")

option = input("Choose option: ")
text = input("Enter text: ")

table = str.maketrans(
    "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz",
    "NOPQRSTUVWXYZABCDEFGHIJKLMnopqrstuvwxyzabcdefghijklm"
)
converted = text.translate(table)

if option == "1":
    print(f'Ciphertext is "{converted}"')
elif option == "2":
    print(f'Plaintext is "{converted}"')