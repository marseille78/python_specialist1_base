# Задание 7.

# Даны две метки времени одного дня. Метка времени состоит из полного количества часов, минут и
# секунд, например: 1 15 23 - один час 15 минут и 23 секунды. Первая метка времени произошла
# раньше второй.

# Напишите код, который вычисляет разницу между двумя метками в секундах.

hours_1 = input('Метка 1. Часы: ')
minutes_1 = input('Метка 1. Минуты: ')
seconds_1 = input('Метка 1. Секунды: ')

hours_2 = input('Метка 2. Часы: ')
minutes_2 = input('Метка 2. Минуты: ')
seconds_2 = input('Метка 2. Секунды: ')

hours_1 = int(hours_1)
minutes_1 = int(minutes_1)
seconds_1 = int(seconds_1)

hours_2 = int(hours_2)
minutes_2 = int(minutes_2)
seconds_2 = int(seconds_2)

marker_1 = hours_1 * 60 * 60 + minutes_1 * 60 + seconds_1
marker_2 = hours_2 * 60 * 60 + minutes_2 * 60 + seconds_2

print(marker_2 - marker_1)