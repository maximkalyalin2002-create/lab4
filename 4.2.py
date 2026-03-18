mesto = int(input("Введите номер места: "))
if mesto > 54 or mesto <1:
    exit("Такого места НЕТТТТТТ!!!!")
if mesto % 2 == 0:
    print("Верхнее")
else:
    print("Нижнее")

if mesto <= 36:
    print("Место в купе")
else:
    print("Место боковое")