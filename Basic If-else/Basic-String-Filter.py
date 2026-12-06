text = input('Enter text: ')
filter = input('Enter filter word: ')
mask_text = text.replace(filter, '*' * len(filter))
print(f'Text after filter is "{mask_text}"')
