def word_count(text):
    return len(text.split())

total_word = 0

while True:
    l = input('Enter text: ')
    if l == 'end':
        break
    total_word = total_word + word_count(l)

print(f'Got {total_word} words')