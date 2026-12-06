def count(word_list):
    c = {}
    for n in word_list:
        if  n in c:
            c[n] += 1
        else:
            c[n] = 1
    return c


w = int(input('Word = '))
word = []
for _ in range(w):
    word.append(input('>>> '))

rs = count(word)

print('Ans =>')
print(len(rs))
print(*rs.values())