a = input('Enter Token number: ').strip()
if not a or any(ch not in ('0', '1') for ch in a):
    print('Your token is invalid')
else:
    t = len(a)
    one = a.count('1')
    zero = a.count('0')
    if one > 0 and (t % one) == zero:
        print('You get jackpot!!')
    else:
        print('See you next time, have a nice day.')