number = []

for i in range(1, 21):
    num = int(input(f"Enter number #{i}: "))
    number.append(num)

unique_nums = sorted(set(number))
print("Unique numbers is", *unique_nums)

even_pos_num = unique_nums[::2]
avg = sum(even_pos_num) / len(even_pos_num)
print(f"Average number of even position in list is {avg:.2f}")