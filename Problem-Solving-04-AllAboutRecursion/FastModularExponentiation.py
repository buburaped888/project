def mod_pow(a, b, m):

    if m == 1:
        return 0

    if b == 0:
        return 1 % m

    half = mod_pow(a, b // 2, m)
    result = (half * half) % m

    if b % 2 == 1:
        result = (result * (a % m)) % m

    return result

t = int(input())
for _ in  range(t):
    a, b, m = map(int, input().split())
    print(mod_pow(a, b, m))
