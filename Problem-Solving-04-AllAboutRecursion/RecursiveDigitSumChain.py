def suM(n):

    if n < 10:
        return n

    return (n % 10) + suM(n // 10)
def chain(n, step=0):

    if n < 10:
        print(n)
        print(step)
        return

    print(n, end=" -> ")
    chain(suM(n), step + 1)

n = int(input())
chain(n)