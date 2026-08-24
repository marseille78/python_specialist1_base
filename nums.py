import random

# n1 = random.randrange(5) # [0:5)
n1 = random.randrange(1, 11) # [1:11)
n2 = random.randrange(1, 11)

answer = input(f'Сколько будет {n1}+{n2}?: ')
answer = int(answer)

test = answer.replace('.', '', 1)

while True:
    if not test.isdigit():
        print('Надо ввести число')
    else:
        break

else:
    if answer == test:
        answer = int(answer)
    else:
        answer = float(answer)

    if int(answer) == n1+n2:
        print('Правильно')
    else:
        print('Плохо')