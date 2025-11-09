def mod3(n):
    if n % 3 == 0:
        return "Делится"
    else:
        return "Не делится"

n = int(input())
print(mod3(n))