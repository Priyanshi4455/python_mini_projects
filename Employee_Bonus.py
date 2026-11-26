experience = 2
salary = 60000
performance = 95

if experience >= 1 and salary >= 50000:
    if performance >= 90:
        bonus_percent = 20
    elif performance >= 75:
        bonus_percent = 10
    else:
        bonus_percent = 5
elif salary < 50000:
    bonus_percent = 15 if performance >= 90 else 5
else:
    bonus_percent = 0

bonus = salary * bonus_percent / 100
print("Bonus Percentage =", bonus_percent)
print("Bonus Amount =", bonus)

# OUTPUT
Bonus Percentage = 20
Bonus Amount = 12000.0
