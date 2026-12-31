import math

p = 1
for n in range(1, 20):
    p *= math.cos(n) / (n + 1)
print("for - p =", p)

p = 1
n = 1
while n <= 19:
    p *= math.cos(n) / (n + 1)
    n += 1
print("while - p =", p)

s = 0
for n in range(1, 11):
    for m in range(1, 13):
        s += math.cosh(1 / 4**n) + math.sinh(1 / 2**(m - n))
print("for-for - s =", s)

s = 0
n = 1
while n <= 10:
    m = 1
    while m <= 12:
        s += math.cosh(1 / 4**n) + math.sinh(1 / 2**(m - n))
        m += 1
    n += 1
print("while-while - s =", s)

s = 0
n = 1
while n <= 10:
    for m in range(1, 13):
        s += math.cosh(1 / 4**n) + math.sinh(1 / 2**(m - n))
    n += 1
print("while-for - s =", s)
