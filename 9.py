# f = open('9-154.txt')
# k = 0
# for s in f:
#     a = sorted([int(x) for x in s.split()])
#     if (a[0] + a[4]) ** 2 > (a[1] ** 2 + a[2] ** 2 + a[3] ** 2):
#         k+=1
# print(k)

# f = open('9-160.txt')
# k = 0
# for s in f:
#     a = sorted([int(x) for x in s.split()])
#     if (a[3] < (a[2] + a[1] + a[0])) and ( (a[0] + a[1] == a[2] + a[3]) or (a[1] + a[3] == a[2] + a[0]) or (a[0] + a[3] == a[1] + a[2])):
#         k+=1
# print(k)

# f = open('9-170.txt')
# k = 0
# for s in f:
#     a = sorted([int(x) for x in s.split()])
#     a2 = sorted([int(x) for x in a if a.count(x)] > 1)
#     a3 = sorted([int(x) for x in a if x % 2 == 1])
#     if len(a2) > 0:
#         k+=1
# print(k)

# f = open('9-194.txt')
# k = 0
# for s in f:
#     a = sorted([int(x) for x in s.split()])
#     a2 = sorted([int(x) for x in a if a.count(x) == 1] )
#     a3 = sorted([int(x) for x in a if x % 2 == 1])
#     a4 = sorted([int(x) for x in a if x % 2 == 0])
#     if len(a2) == 5:
#         if len(a3) > len(a4) and sum(a3) < sum(a4):
#             k+=1
# print(k)

# f = open('9-210.txt')
# k = 0
# for s in f:
#     a = sorted([int(x) for x in s.split()])
#     if a.count(a[0]) == 1:
#             if a.count(a[1]) > 1 or a.count(a[2]) > 1 or a.count(a[3]) > 1 or a.count(a[4]) > 1 or a.count(a[5]) > 1:
#                 if (a[0] + a[5]) < 2 * ((a[1] + a[2] + a[3] + a[4]) / 4):
#                     k+=1
# print(k)

# f = open('9-225.txt')
# k = 0
# for s in f:
#     a = sorted([int(x) for x in s.split()])
#     a1 = set(a)
#     if len(a1) == 4:
#         if (a[0] + a[4]) ** 2 < a[1] ** 2 + a[2] ** 2 + a[3] ** 2:
#             k+=1 
# print(k)

# f = open('9-222.txt')
# k = 0
# for s in f:
#     k+=1
#     a = sorted([int(x) for x in s.split()])
#     a1 = set(a)
#     if len(a1) == 5:
#         num = sum(a) - sum(a1)
#         if num >= ((sum(a1) - num)/4):
#             print(k)
#             break

# f = open('9-226.txt')

# for s in f:
#     a = sorted([int(x) for x in s.split()])
#     a1 = set(a)
#     if len(a1) == 5 and  and a.count(a[6]) == 1:
#         print(sum(a), s, sep='\n')