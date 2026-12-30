# Работа со списками

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Умножение чётных элементов на 2
even_numbers = [x * 2 for x in numbers if x % 2 == 0]

# Добавление нечётных элементов
odd_numbers = []
for x in numbers:
    if x % 2 != 0:
        odd_numbers.append(x)

print("Исходный список:", numbers)
print("Чётные элементы, умноженные на 2:", even_numbers)
print("Нечётные элементы:", odd_numbers)
