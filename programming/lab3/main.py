print("вводите числа по одному, для конца ввода нажмите Ctrl+Z и Enter")

s = 0
n = 0
while True:
    try:
        a = input()
    except EOFError:
        break
    if a.strip() == "":
        continue

    x = float(a)
    if n == 0:
        a1 = x
        a2 = x
    if x < a1:
        a1 = x
    if x > a2:
        a2 = x

    s += x
    n += 1
    print("среднее =", s / n)
    print("размах =", a2 - a1)
