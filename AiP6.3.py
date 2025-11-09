def magic_date(d):
    day, month, year = d.split('.')

    day = int(day)
    month = int(month)
    year = int(year)


    if day < 1 or day > 31:
        return False
    if month < 1 or month > 12:
        return False
    if year < 1000 or year > 9999:
        return False

    last_two = year % 100

    if day * month == last_two:
        return True
    else:
        return False



n = input()
print(magic_date(n))