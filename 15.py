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

# 3827 ДЕЛ(A, 35) ∧ (ДЕЛ(730, x) → (¬ДЕЛ(A, x) → ¬ДЕЛ(110, x))) 

def f(n):
    for x in range(1,10**5):
        if not( (n%35==0) and ( (730%x==0) <= ( (not(n%x==0)) <= (not(110%x==0))))):
            return False
    return True
c=0
for i in range(1,1001):
    if f(i):
        c+=1
print(c)

