g = input('Enter Gender (M/W): ').strip()

if g not in ('M', 'W'):
    print(f'{g} is not M or W')
else:
    y = int(input('Enter current year: '))
    b = int(input('Enter your birth year: '))
    w = float(input('Enter your weight (kg): '))
    h = float(input('Enter your height (cm): '))
    print('- - - - - -')
    age = y - b
    bmi = w / ((h/100)**2)
    
    if g == 'M':
        bmr = 66.5 + (13.75 * w) + (5.003 * h) - (6.755 * age)
    else:
        bmr = 655.1 + (9.563 * w) + (1.85 * h) - (4.676 * age)
    
    print(f'Your age = {age}')
    print(f'Your BMI = {bmi:.3f}')
    print(f'Your BMR = {bmr:.3f}')