def to_base(n, base):
    digits = []
    while n>0:
        digits.append(n % base)
        n //= base
    return digits[::-1]

n = 625 ** 90 + 125 ** 120 - 5 * 25
digits = to_base(n, 25)

count = sum(1 for d in digits if d % 2 == 0)
print(count)
