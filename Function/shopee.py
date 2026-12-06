def discount(pro, price):
    if pro == 'food':
        return price * 0.97
    elif pro == 'medicine':
        return price * 0.99
    elif pro == 'shoes':
        return price * 0.80
    else:
        return price

type = input('Enter product type: ')
value = float(input('Enter price: '))

f_price = discount(type, value)
print(f'Price after discount is {f_price:.2f}')