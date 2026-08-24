# whatsnumber.py

import random

num = random.randrange(1, 11)


while True:
    answer = input('Введите число: ')

    if not answer.isdigit():
        print('Надо ввести число!')
        continue

    answer = int(answer)

    if answer > num:
        print('Меньше')
    elif answer < num:
        print('Больше')
    else:
        print('Правильно!')
        break