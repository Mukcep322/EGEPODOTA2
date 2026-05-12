def to_base(n, base):
    digits = []
    while n > 0:
        digits.append(n % base)
        n//=base
    return digits[::-1]


count = 0

end = 0

for x in range(28000):
    num = 4 * 28 ** 10 + 3 * 28 ** 6 + 28 ** 3 - x

    val = to_base(num, 28)


    current = sum(1 for d in val if d == 0)

    if(current > count):
        count = current
        end = num
print(end)

# count = 0

# for x in range(3,96):
#     three = to_base(x,3)
#     five = to_base(x, 5)

#     first_five = five[0]

#     last_three = three[-1]
#     second_last_three = three[-2]

#     if(last_three == 1 and second_last_three == 2):
#         if (first_five == 3):
#             print(three, five, x)
#             count+=1
# print(count)

