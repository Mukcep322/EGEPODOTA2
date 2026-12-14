# # 2570
# from math import sqrt

# def d(x):
#     nums = set()
#     for i in range(1, int(sqrt(x))+1):
#         if x % i == 0:
#             nums.add(i)
#             nums.add(x//i)
#     return sorted(nums)

# i1,i2 = 135743, 135789

# for i in range(i1, i2+1):
#     de = d(i)
#     if len(de) == 6:
#         print(de[-2], de[-1])

# # 2573
# from math import sqrt

# def d(x):
#     nums = set()
#     for i in range(1, int(sqrt(x))+1):
#         if x % i == 0:
#             nums.add(i)
#             nums.add(x//i)
#     return sorted(nums)

# # i1, i2 = int(input()), int(input())
# i1,i2 = 190061, 190072

# for i in range(i1, i2+1):
#     de = d(i)
#     de = [i for i in d(i) if i % 2 != 0]
#     if len(de) == 4:
#         print(de[-2], de[-1])

# 7502
from math import sqrt

def d(x):
    nums = set()
    for i in range(2, int(sqrt(x))+1):
        if x % i == 0:
            nums.add(i)
            nums.add(x//i)
    return sorted(nums)

# for i in range(799000, 800000):
#     de = d(i)
#     if len(de) > 3:
#         m = max(de) + min(de)
#         if m % 10 == 2:
#             print(i, m)

# 1

# for i in range(154026, 154043+1):
#     de = d(i)
#     if len(de) == 2:
#         print(de[-1], i)

# 2
# k = 0
# i = 150001
# while k < 7:
#     s = sum(d(i))
#     if s % 13 == 10:
#         print(i, s)
#         k += 1
#     i += 1

# 3
# k = 0
# i = 250201
# while k < 5:
#     de = d(i)
#     if len(de) >= 2:
#         m = max(de) + min(de)
#         if m % 123 == 17:
#             print(i, m)
#             k += 1
#     i += 1

# 4
#k = 0
# i = 550001
# while k < 5:
#     de = d(i)
#     if len(de) > 0:
#         f = sum(de) // len(de)
#         if f % 31 == 13:
#             print(i, f)
#             k += 1
#     i += 1 

# 5
# from math import sqrt

# def d5(x):
#     nums = []
#     for i in range(2, int(sqrt(x))+1):
#         if x % i == 0:
#             nums.append(i)
#             if len(nums) == 5:
#                 break
#     return nums

# k = 0
# i = 400000001
# while k < 5:
#     de = d5(i)
#     if len(de) == 5:
#         p = de[0] * de[1] * de[2] * de[3] * de[4]
#         if p % 100 == 17 and p <= i:
#             print(p, de[-1])
#             k += 1
#     i += 1

# 6
# from math import sqrt

# def d(x):
#     nums = set()
#     for i in range(1, int(sqrt(x))+1):
#         if x % i == 0:
#             nums.add(i)
#             nums.add(x//i)
#     return sorted(nums)

# for i in range(190201, 190260+1):
#     de = [x for x in d(i) if x % 2 == 0]
#     if len(de) == 4:
#         print(de[-1], de[-2])

# 7
# for i in range(1204300, 1204380+1):
#     de = [x for x in d(i) if x % 2 == 0 and x != i]
#     s = sum(de)
#     if s != 0 and s % 10 == 0:
#         print(i, s)

# 8
# from math import sqrt

# def d(x):
#     nums = set()
#     for i in range(2, int(sqrt(x))+1):
#         if x % i == 0:
#             nums.add(i)
#             nums.add(x//i)
#     return sorted(nums)

# def f(x):
#     nums = []
#     i = 2
#     while i * i <= x:
#         while x % i == 0:
#             nums.append(i)
#             x //= i
#         i += 1
#     if x > 1:
#         nums.append(x)
#     return nums

#
# from fnmatch import *

# for i in range(0, 10**8, 171):
#     if fnmatch(str(i), '1*23??56'):
#         print(i, i //171)

#
# from fnmatch import *

# for i in range(0, 10**10, 2024):
#     if fnmatch(str(i), '1*2322?2'):
#         print(i, i //2024)

# 12?34?56?789 // 151
# for i1 in range(10):
#     for i2 in range(10):
#         for i3 in range(10):
#             x = int(f'12{i1}34{i2}56{i3}789', [i1 for i1 in range(10)])
#             if x % 151 == 0:
#                 print(x, x//151)

# 6655
# # 123?4*6579< 10**12
# nums = []

# for i1 in range(10):
#     for i2 in range(1000):
#         nums.append(int(f'123{i1}4{i2}5679'))
#     nums.append(int(f'123{i1}45679'))

# dl = 4013
# for num in nums:
#     if num % dl == 0:
#         print(num, num // dl)

# 10**12 123*456*789

# from itertools import product

# nums = []
# ans = []

# for len in range(4):
#     for x in product('0123456789', repeat=len):
#         nums.append(''.join(x))
# for i1 in nums:
#     for i2 in nums:
#         x = int(f'123{i1}456{i2}789')
#         if x < 10**12:
#             ans.append(x)

# ans = sorted(ans)

# for i in ans:
#     if i % 279:
#         print(i, i//279)


# 123*hx56 //206

# from itertools import product

# nums = []
# ans = []

# for len in range(2):
#     for num in product([str(i) for i in range(10)], repeat=len):
#         nums.append(''.join(num))

# for i0 in nums:        
#     for i1 in [num for num in range(1,10, 2)]:
#         for i2 in [num for num in range(0,10, 2)]:
#             num = int(f'123{i0}{i1}{i2}56')
#             ans.append(num)

# print(*[num for num in ans if num % 206 == 0],*[num // 206 for num in ans if num % 206 == 0], sep='\n')

# from fnmatch import *

# # help(fnmatch)

# for i in range (0, 10**8,206):
#     if fnmatch(str(i), '123*[13579][02468]56'):
#         print(i, i//206)

# 1a2157b4 //133 10**10
# from itertools import product

# nums = []
# ans = []
# for len in range(4):
#     for char in product([str(i) for i in range(1,10,2)], repeat = len):
#         nums.append(''.join(char))

# for c2 in nums:
#     for c1 in [i for i in range(0,10,2)]:
#         num = int(f'1{c1}2157{c2}4')
#         if num % 133 == 0:
#             ans.append(num)
# print(*[i for i in ans])


# 

def f(n: int) -> list[int]:
  ans = set()
  d = 2
  while d * d <= n:
    while n % d == 0:
      ans.add(d)
      n //= d
    d += 1
  if n > 1:
    ans.add(n)
  return ans

c=0
for num in range(250000, 10**8):
    d = [int(i) for i in f(num)]
    if c == 5:
       break
    s = 0
    for char in d:
       sum = sum + char
    if s != 0 and s%17 != 0:
        c+=1
        print(num, s)
