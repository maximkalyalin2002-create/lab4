year = int(input("Введите год: "))
2
if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print("Год", year, "- високосный")
else:
    print("Этот год не високосный")
    