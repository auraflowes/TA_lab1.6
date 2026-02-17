def summ(n):
    """
    Обчислення суми елементів списку рекрусивно
    :param n: кількість елементів списку
    :return: сума елементів списку
    """
    if not n:
        return 0
    else:
        return n[0] + summ(n[1:])

#Перший випадок
my_list = [1, 2, 3, 4, 5]
result = summ(my_list)
print("Сума елементів списку:", result)

#Другий випадок
my_list2 = []
result2 = summ(my_list2)
print("Сума елементів списку:", result2)
