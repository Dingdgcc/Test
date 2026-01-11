# Практика: Повторение
#   Пусть игра продолжается только с чётными числами. Напиши функцию, которая будет отсеивать
#   нечётные числа из игры. Закоммить свои изменения и загрузи их в GitHub.
import random

points = {
    "comp": 0,
    "player": 0
}


def is_odd(number: int):
    if number % 2 == 0:
        return False
while True:
    a=random.randint(10,110)