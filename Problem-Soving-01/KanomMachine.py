print('Kanom Machine')
print('  1. Khanom Jak             7 Baht')
print('  2. Khanom Kruy           13 Baht')
print('  3. Khanom Keemod          9 Baht')
print('  4. Khanom Co              3 Baht')
print('  5. Khanom Dokdon         22 Baht')

menu = {
    1: ('Khanom Jak', 7),
    2: ('Khanom Kruy', 13),
    3: ('Khanom Keemod', 9),
    4: ('Khanom Co', 3),
    5: ('Khanom Dokdon', 22),
}

order = int(input('Enter your order: '))
qt = int(input('Enter quantity: '))

total = menu[order][1] * qt
print(f'Total: {total} baht')

while total > 0:
    m = int(input('Enter your money: '))
    total -= m

if total < 0:
    change = -total
    print(f'Change: {change} Baht')
    for coin in [10, 5, 2, 1]:
        count = change // coin
        change %= coin
        if count == 1:
            print(f'   {coin}: {count} coin')
        elif count > 1:
            print(f'   {coin}: {count} coins')

print('Thank you')