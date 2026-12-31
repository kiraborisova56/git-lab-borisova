a = [float(x) for x in input("числа через пробел - ").split()]
b = [2 * x if x < 5 else x / 2 for x in a]
print("b =", b)

a = [int(x) for x in input("целые числа через пробел - ").split()]
n = len(a)
for i in range(n):
    if a[i] % 2 == 0:
        a[i] *= 2
    else:
        a.append(a[i])

print("a =", a)

a = [int(x) for x in input("целые числа через пробел - ").split()]
k = int(input("номер серии больше 1 - "))
n = len(a)
i = 1
while i < n and a[i] == a[0]:
    i += 1

j = i
m = 2
while j < n:
    p = j
    while j < n and a[j] == a[p]:
        j += 1
    if m == k:
        a[:j] = a[p:j] + a[i:p] + a[:i]
        break
    m += 1

print("после перестановки -", a)
