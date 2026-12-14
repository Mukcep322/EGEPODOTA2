# def f(n):
#     if  n > 1:
#         return f(n-1) + 5 * n**2
#     if n == 1:
#         return 2

# print(f(39))

# ---------------- 2 ----------------
# ans 1112057
# def f(n):
#     if n > 3:
#         return n + 3
#     if n >= 3 and n%3==0:
#         return (n+2) * f(n-4)
#     if n >= 3 and n%3!=0:
#         return f(n-1) + 2 * f(n-2)

# print(f(20))

# ---------------- 3 ----------------
# def f(n):
#     if n == 1:
#         return 1
#     if n > 1:
#         return 2 * f(n-1) + g(n-1) -2 
# def g(n):
#     if n == 1:
#         return 1
#     if n > 1:
#         return f(n-1) + 2 * g(n-1)

# print(f(14) + g(14))

# ---------------- 1 ----------------
# def f(n):
#     if n == 1:
#         return 1
#     if n > 1:
#         return 2*f(n-1) + g(n-1) - 2
# def g(n):
#     if n == 1:
#         return 1
#     if n > 1:
#         return f(n-1) + 2 * g(n-1)
# print(f(14) + g(14))

# ---------------- 2 ----------------

# def f(n):
#     if n < 3:
#         return n+1
#     if n >= 3 and n % 2 == 0:
#         return f(n-2) + n - 2
#     if n >= 3 and n % 2 != 0:
#         return f(n+2) + n + 2
# c=0
# for i in range(10000):
#     try:
#         if len(str(f(i))) == 5: 
#             c+=1
#         i+=1
#     except: pass
# print(c)

# ---------------- 3 ----------------