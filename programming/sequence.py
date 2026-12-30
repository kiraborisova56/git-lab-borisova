# Обработка последовательности чисел

numbers = []

n = int(input("Введите количество чисел: "))

for i in range(n):
    x = float(input("Введите число: "))
    numbers.append(x)

    average = sum(numbers) / len(numbers)
    difference = max(numbers) - min(numbers)

    print("Текущее среднее:", average)
    print("Размах:", difference)
