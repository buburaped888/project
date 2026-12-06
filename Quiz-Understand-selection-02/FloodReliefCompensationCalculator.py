"""print('===================================================')
print('      Flood Relief Compensation Calculator       ')
print('===================================================')
print('Please answer the following questions truthfully.')
print('')
print('[Part 1: Housing Damage]')
print('   1. Own Home (Compensation: 5,000 THB)')
print('   2. Rented Home (Compensation: 3,000 THB)')


total = 0

while True:
    type_home = input('Please select your housing type (enter 1 or 2): ').strip()
    if type_home == '1':
        total += 5000
        print(' -> Added 5,000 THB for own home compensation.')
        break
    elif type_home == '2':
        total += 3000
        print(' -> Added 3,000 THB for rented home compensation.')
        break


print('')
print('[Part 2: Additional Damages (answer y/n)]')


while True:
    moto = input('Was your motorcycle damaged? (y/n): ').lower().strip()
    if moto == 'y':
        total += 300
        print(' -> Added 300 THB for motorcycle damage.')
        break
    elif moto == 'n':
        break

while True:
    car = input('Was your car damaged? (y/n): ').lower().strip()
    if car == 'y':
        total += 1000
        print(' -> Added 1000 THB for car damage.')
        break
    elif car == 'n':
        break

while True:
    kit = input('Were your kitchen appliances damaged? (y/n): ').lower().strip()
    if kit == 'y':
        total += 2000
        print(' -> Added 2,000 THB for kitchen appliance damage.')
        break
    elif kit == 'n':
        break


print('')
print('---------------------------------------------------')
print(f'Total compensation to be received: {total} THB')
print('---------------------------------------------------')"""






print("=" * 51)
print("      Flood Relief Compensation Calculator       ")
print("=" * 51)
print("Please answer the following questions truthfully.")
print()

print("[Part 1: Housing Damage]")
print("   1. Own Home (Compensation: 5,000 THB)")
print("   2. Rented Home (Compensation: 3,000 THB)")
housing = input("Please select your housing type (enter 1 or 2): ").strip()

total = 0

if housing == "1":
    total += 5000
    print(" -> Added 5,000 THB for own home compensation.")
elif housing == "2":
    total += 3000
    print(" -> Added 3,000 THB for rented home compensation.")

print()
print("[Part 2: Additional Damages (answer y/n)]")

moto = input("Was your motorcycle damaged? (y/n): ").strip().lower()
if moto == "y":
    total += 300
    print(" -> Added 300 THB for motorcycle damage.")

car = input("Was your car damaged? (y/n): ").strip().lower()
if car == "y":
    total += 1000
    print(" -> Added 1,000 THB for car damage.")

kitchen = input("Were your kitchen appliances damaged? (y/n): ").strip().lower()
if kitchen == "y":
    total += 2000
    print(" -> Added 2,000 THB for kitchen appliance damage.")

print()
print("-" * 51)
print(f"Total compensation to be received: {total} THB")
print("-" * 51)