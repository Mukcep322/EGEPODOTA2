# 5055
f = [int(x) for x in open('17-282.txt')]

c = 0
ans = -10**10
m = min([x for x in f if x % 17 == 0])

for i in range(len(f) - 1):
    if f[i] % m == 0 or f[i + 1] % m == 0:
        c += 1
        ans = max(ans, f[i] + f[i + 1])

print(c, ans)


# 5373
f = [int(x) for x in open('17-339.txt')]

c = 0
ans = -10**10
m = min([x for x in f if x > 0 and x % 19 == 0])

for i in range(len(f) - 1):
    if f[i] + f[i + 1] < m:
        c += 1
        ans = max(ans, f[i] + f[i + 1])

print(c, abs(ans))


# 4305
f = [int(x) for x in open('17-3.txt')]

c = 0
ans = -10**10

for i in range(len(f) - 2):
    a, b, d = f[i], f[i + 1], f[i + 2]
    if (a % 7 == 0 or b % 7 == 0 or d % 7 == 0) and abs(a + b + d) % 10 == 5:
        c += 1
        ans = max(ans, a + b + d)

print(c, ans)