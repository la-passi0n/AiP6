def lucky_ticket(n):
    length = 0

    for i in n:
        length += 1

    if length % 2 != 0:
        return 'Только чётное кол-во цифр'

    half = length // 2

    sum_first = 0
    i = 0
    while i < half:
        digit = int(n[i])
        sum_first += digit
        i += 1

    sum_second = 0
    j = half
    while j < length:
        digit = int(n[j])
        sum_second += digit
        j += 1

    if sum_first == sum_second:
        return 'Счастливый'
    else:
        return 'Не счастливый'

print(lucky_ticket(input()))