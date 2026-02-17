def my_generator(start, step, count):
    """
    Генератор, який генерує послідовність чисел
    :param start: початкове число
    :param step: крок між числами
    :param count: кількість чисел для генерації
    :return: послідовність чисел
    """
    current = start
    for _ in range(count):
        yield current
        current += step

for number in my_generator(0, 2, 5):
    print(number)
