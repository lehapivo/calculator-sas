import math


# Рассчитать гипотенузу
def get_hypotenuse(a, b):
    return math.hypot(a, b)


# Получить площадь прямоугольного треугольника
def get_area(a, b):
    return a * b / 2


if __name__ == "__main__":
    a = int(input("Введите a: "))
    b = int(input("Введите b: "))
    print("c =", get_hypotenuse(a, b))
    print("S =", get_area(a, b))
