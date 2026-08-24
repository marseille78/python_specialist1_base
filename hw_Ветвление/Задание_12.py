# Задание 12.

# Даны два целых числа. Первое - в диапазоне от 1 до 12 календарный месяц. Второе - в диапазоне от
# 1 до 31 день месяца заданного первым числом.
# Напечатайте дату для следующего дня от заданного в формате день-месяц-год для текущего года.

# Пример ввода 1
# 3
# 30
# Пример вывода 1
# 31-3-2018

# Пример ввода 2
# 3
# 31
# Пример вывода 2
# 1-4-2018

month = input('Введите месяц: ')
day = input('Введите день: ')

month = int(month)
day = int(day)

max_day = 0

if month == 1 or month == 3 or month == 5 or month == 7 or month == 8 or month == 10 or month == 12:
    max_day = 31
elif month == 2:
    max_day = 28
else:
    max_day = 30

next_day = 0

if day == max_day:
    next_day = 1
    month += 1
else:
    next_day = day + 1

print(f'{next_day}-{month}-2026')