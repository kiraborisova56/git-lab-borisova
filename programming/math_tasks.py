import math

# Вычисление произведения
n = 5
product = 1

for i in range(1, n + 1):
    product *= math.cos(i) / (i + 1)

print("Произведение:", product)

# Вычисление суммы с cosh
s = 0
for i in range(1, n + 1):
    s += math.cosh(i)

print("Сумма cosh:", s)

# Вычисление суммы с sinh
total = 0
i = 1

while i <= n:
    total += math.sinh(i)
    i += 1

print("Сумма sinh:", total)
