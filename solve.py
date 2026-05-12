# def base(n, base):
#     digits = []
#     while n > 0:
#         digits.append(n % base)
#         n //= base
#     return digits[::-1]

# n = 9 ** 2025 + 9 ** 1000 

# for x in range(5769):
#     val = n - x
#     total = base(val, 9)

#     count = sum(1 for d in total if d == 0)

#     if(count == 1026):
#         print(x)

# def base(n, base):
#     digits = []
#     while n > 0:
#         digits.append(n % base)
#         n //= base
#     return digits[::-1]

# n =  5 ** 2025 + 5 ** 1500

# for x in range(2735):
#     val = n - x
#     total = base(val, 5)

#     count = sum(1 for d in total if d == 0)

#     if(count == 527):
#         print(x)

# def base(n, base):
#     digits = []
#     while n > 0:
#         digits.append(n % base)
#         n //= base
#     return digits[::-1]

# n = 6 ** 2025 + 6 ** 25 

# for x in range(1000):
#     val = n - x
#     total = base(val, 6)

#     count = sum(1 for d in total if d == 0)

#     if(count == 2002):
#         print(x)

# def base(n, base):
#     digits = []
#     while n > 0:
#         digits.append(n % base)
#         n //= base
#     return digits[::-1]

# n = 7 ** 1040 + 7 ** 40

# for x in range(800):
#     val = n - x
#     total = base(val, 7)

#     count = sum(1 for d in total if d == 0)

#     if(count == 1002):
#         print(x)


# def base(n, base):
#     value = 0
#     for d in n:
#         value = value * base + d
#     return value

# for x in range(23):
#     first = [1, x, 1, x, 1, x, 1, x, 1]
#     second = [2, 0, x, 2, 4]
#     third = [1, x, 2, 3, 5]

#     total = base(first, 23) + base(second, 23) + base(third, 23)

#     if(total % 22 == 0):
#         print(total / 22)

# def base(n, base):
#     value = 0
#     for d in n:
#         value = value * base + d
#     return value

# for x in range(23):
#     first = [2, x, x, 3, 4, 1, 0, 1, 1]
#     second = [2,2, 0, x, 4]
#     third = [1, 1, 0, x, 6]

#     total = base(first, 23) + base(second, 23) + base(third, 23)

#     if(total % 22 == 0):
#         print(total / 22)

# def base(n, base):
#     value = 0
#     for d in n:
#         value = value * base + d
#     return value

# for x in range(25):
#     first = [1, x, 2, x, 3, x, 4, x, 5]
#     second = [2, x , 0, 2, 4]
#     third = [1, x ,0, 9, 9]

#     total = base(first, 25) + base(second, 25) + base(third, 25)

#     if(total % 24 == 0):
#         print(total / 24)

# def base(n, base):
#     value = 0
#     for d in n:
#         value = value * base + d
#     return value

# for x in range(19):
#     first = [3, x, 2, x, 1, x, 0, x ,1]
#     second = [x, 2, 0, 2, 4]
#     third = [1, x, 0, 7, 7]

#     total = base(first, 19) + base(second, 19) + base(third, 19)

#     if(total % 18 == 0):
#         print(total / 18)


# def base(n, base):
#     digits = []
#     while n > 0:
#         digits.append(n % base)
#         n //= base
#     return digits[::-1]

# n = 4 * 25 ** 2022 - 2 * 5 ** 2000 + 125**1011 - 3 * 5 ** 100 - 600

# val = base(n, 5)


# count = sum(1 for d in val if d == 4)

# print(count)


# def base(n, base):
#     digits = []
#     while n > 0:
#         digits.append(n % base)
#         n //= base
#     return digits[::-1]

# n = 4 ** 2022 - 6 * 4 **522 + 5 * 64 ** 510 - 3 * 2 **330 - 100

# val = base(n, 8)


# count = sum(1 for d in val if d == 7)

# print(count)


# def base(n, base):
#     digits = []
#     while n > 0:
#         digits.append(n % base)
#         n //= base
#     return digits[::-1]

# n = 1331 ** 650 - 55 * 121 ** 610 + 77 * 11 ** 510 - 3 * 11 ** 100 - 221

# val = base(n, 11)


# count = sum(1 for d in val if d == 10)

# print(count)

# def base(n, base):
#     digits = []
#     while n > 0:
#         digits.append(n % base)
#         n //= base
#     return digits[::-1]

# n = 5 ** 2022 - 2 * 5 ** 1010 + 25 ** 850 + 2500

# val = base(n, 5)


# count = sum(1 for d in val if d == 4)

# print(count)

# def base(n, base):
#     digits = []
#     while n > 0:
#         digits.append(n % base)
#         n //= base
#     return digits[::-1]

# n = 3 ** 2021 + 5 * 3 ** 2000 + 3 ** 501 + 5 * 3 ** 500 + 1

# val = base(n, 9)


# count = sum(1 for d in val if d == 0)

# print(count)

# def base(n, base):
#     digits = []
#     while n > 0:
#         digits.append(n % base)
#         n //= base
#     return digits[::-1]

# n = 5 ** 2019 - 5 ** 1019 + 25 ** 600 -125

# val = base(n, 5)


# count = sum(1 for d in val if d == 4)

# print(count)

# def base(n, base):
#     digits = []
#     while n > 0:
#         digits.append(n % base)
#         n //= base
#     return digits[::-1]

# n = 3 ** 2020 - 3 ** 1020 + 9** 800 - 81

# val = base(n, 3)


# count = sum(1 for d in val if d == 2)

# print(count)

# def base(n, base):
#     digits = []
#     while n > 0:
#         digits.append(n % base)
#         n //= base
#     return digits[::-1]

# n = 4 ** 700 + 4 ** 100 - 16 ** 100 - 64

# val = base(n, 4)


# count = sum(1 for d in val if d == 3)

# print(count)

# def base(n, base):
#     digits = []
#     while n > 0:
#         digits.append(n % base)
#         n //= base
#     return digits[::-1]

# n = 3 ** 333 + 3 ** 22 - 9 ** 111 - 8

# val = base(n, 3)


# count = sum(1 for d in val if d == 2)

# print(count)