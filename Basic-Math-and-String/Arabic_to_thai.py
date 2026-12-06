a = (input('Enter only 5 Arabic number: ')).strip()
b = str.maketrans('0123456789', '๐๑๒๓๔๕๖๗๘๙')
c = a.translate(b)
print(f'Thai number is {c}')