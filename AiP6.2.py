def del100(n):
    try:
        return 100 / int(n)
    except ValueError:
        return "Ошибка: введите числа, а не текст!"
    except ZeroDivisionError:
        return "Ошибка: нельзя делить на ноль!"

n = input()
print(del100(n))