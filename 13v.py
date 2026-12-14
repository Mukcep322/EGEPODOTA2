# print('x y w z')
# for x in range(2):
#     for y in range(2):
#         for w in range(2):
#             for z in range(2):
#                 if ((x and not(y)) or (x == z) or  w) == 0:
#                     print(w,x,y,z)


# n = int(input())
# b = bin(n)[2:]

# if n % 2 == 0:
#     b = '10' + b
# else:
#     b = '1' + b + '01'

# print(int(b, 2))


# from turtle import *

# screensize(500,500)
# tracer(0)

# r = 5
# down()
# for _ in range(4):
#     fd(8 * r)
#     rt(150)
#     fd(8*r)
#     rt(30)

# up()

# for x in range(-150,150):
#     for y in range(-150,150):
#         goto(x*r,y*r)
#         dot(3,'red')
# done()

# def from_base(n, base):
#     value = 0
#     for d in n:
#         value = value * base + d
#     return value

# for x in range(0,17):
#     first = [3,13,4,x]
#     second = [4,x,12,4]

#     num = from_base(first, 16) + from_base(second, 14)

#     if num % 154 == 0:
#         print(num / 154)
#         break

# from functools import cache

# @cache
# def f(n):
#     if n >= 2025:
#         return n
#     else:
#         return n + 3 + f(n+3)
# print(f(23) - f(21))

def f(s, m):
    if s >= 42: return m % 2 == 0
    if m == 0: return 0
    h = [f(s + 1, m - 1), f(s + 5, m - 1), f(s * 3, m - 1)]
    return any(h) if (m - 1) % 2 == 0 else all(h)

print(19, 5)
print(20, [i for i in range(1, 42) if not f(i, 1) and f(i, 3)])
print(21, [i for i in range(1, 42) if not f(i, 2) and f(i, 4)])