# 1
# def f(s,e):
#     if s > e:
#         return 0
#     if s == e:
#         return 1
#     if s < e:
#         return f(s+1,e) + f(s*2,e)

# print(f(2,10))

# 2
# def f(s,e):
#     if s > e:
#         return 0
#     if s == e:
#         return 1
#     if s < e:
#         return f(s+1,e) + f(s*2,e)

# print(f(2,8)*f(8,20))

# 3
# def f(s,e):
#     if s > e:
#         return 0
#     if s == 4:
#         return 0
#     if s == e:
#         return 1
#     if s < e:
#         return f(s+1,e) + f(s*2,e)
    
# print(f(2,16))

# 4
# def f(s,e):
#     if s > e:
#         return 0
#     if s == 14:
#         return 0
#     if s == e:
#         return 1
#     if s < e:
#         return f(s+1,e) + f(s+3,e)
    
# print(f(2,9)*f(9,18))

# 5
# def f(s,e):
#     if s > e:
#         return 0
#     if s == e:
#         return 1
#     if s < e:
#         return f(s+1,e) + f(s*2,e) + f(s+3,e)
    
# print(f(3,10) * f(10,20) * f(20,30))

# 6
# def f(s,e):
#     if s > e:
#         return 0
#     if s == e:
#         return 1
#     if s < e:
#         return f(s+1,e) + f(s+2,e)
    
# print(f(3,14) + f(3,15) )

# 7
# def f(s,e):
#     if s < e:
#         return 0
#     if s == e:
#         return 1
#     if s > e:
#         return f(s-1,e) + f(s-3,e) + f(s//3,e)
    
# print(f(22,2))

# 8
# from functools import cache

# @cache
# def f(s,e):
#     if s < e:
#         return 0
#     if s == e:
#         return 1
#     if s > e:
#         return f(s-8,e) + f(s//2, e)
    
# print(f(102,43) * f(45, 5))

# 9
# -

# 10

def f(s, e, c):
    if s > e or c > 6:
        return 0
    if c == 6:
        return 1 if s == e else 0
    return f(s+1, e, c+1) + f(s+2, e, c+1) + f(s*2, e, c+1)

print(f(1, 22, 0))
