# 2252 (¬ДЕЛ(x, 19) ∨ ¬ДЕЛ(x, 15)) → ¬ДЕЛ(x, A) 

# def f(n):
#     for x in range(1, 10**5):
#         if not( (not(x % 19 == 0) or not(x % 15 == 0)) <= (not(x % n == 0)) ):
#             return False
#     return True

# for i in range(1, 1000):
#     if f(i):
#         print(i)
#         break

# 5106  (ДЕЛ(x, 12) → ¬ДЕЛ(x, 90)) ∨ (x + 2A ≥ 512) 

# def f(n):
#     for x in range(1,10**5):
#         if not(( (x % 12 == 0) <= (not(x%90 == 0))) or ( (x+ 2 * n) >= 512) ):
#             return False
#     return True

# for i in range(1, 1000):
#     if f(i):
#         print(i)
#         break

# 5667 ДЕЛ(x, A) ∨ ((x ∈ B) → ¬ДЕЛ(x, 18))  B = [70; 80]

# def f(n):
#     for x in range(1,10**5):
#         if not( (x%n==0) or ( (70<=x<=80) <= (not(x%18==0))) ):
#             return False
#     return True

# for i in range(1000, 1, -1):
#     if f(i):
#         print(i)
#         break

# 3227

def f(n):
    for x in range(1,10**5):
        if not( (x%n==0) or ( (70<=x<=80) <= (not(x%18==0))) ):
            return False
    return True

for i in range(1000, 1, -1):
    if f(i):
        print(i)
        break
