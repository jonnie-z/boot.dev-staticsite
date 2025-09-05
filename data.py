sum = 0

for i in range(1, 53):
    sum += 36**i

seconds = sum / 1000
minutes = seconds / 60
hours = minutes / 60
days = hours / 24
years = days / 365

print(f'{sum:e}')
print(seconds)
print(minutes)
print(hours)
print(days)
print(years)


def factorial(num):
    if num == 0:
        return 0
    if num == 1:
        return 1

    return num * factorial(num - 1)


print(factorial(52))
