normalYear = [31,28,31,30,31,30,31,31,30,31,30,31]

day = 0
sundays = 0
for year in range(1900, 2000):
    for month in normalYear:
        day += 1
        if month == 1 and year%4 == 0:
            day +=1
        if day %7 == 0:
            sundays +=1

print(sundays)