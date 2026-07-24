# Задание 3.

# Дана строка, которая может содержать букву f.

# Напечатайте позицию первого и последнего вхождения f. Если буква f встречается только один раз, то
# выведите позицию один раз. Если буква f не встречается, напечатайте -1.

# Позиции букв в слове считайте с 0. Например, в слове hello буква h находится в позиции 0, буква e - в
# позиции 1, буква o - в позиции 4.

letter = input('Введите букву: ')
phrase = input('Введите фразу: ')

first_index = phrase.find(letter)
last_index = phrase.rfind(letter)

res = ''

if first_index == -1:
    res = '-1'
elif first_index == last_index:
    res = f'{first_index}'
else:
    res = f'{first_index} {last_index}'

print(res)