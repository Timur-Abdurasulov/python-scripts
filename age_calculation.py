import time
from datetime import date
from random import randint

# entered date
entered_day = randint(-1, 32) # enter your day
entered_month = randint(-1, 13) # enter your month
entered_year = randint(2000, 2024) # enter your year

# current date
current_date = str(date.today())
current_day = int(current_date[8:10])
current_month = int(current_date[5:7])
current_year = int(current_date[0:4])

print(f'- The entered date is {entered_day}.{entered_month}.{entered_year}.')
time.sleep(1)

# date validation
print("- The validation of the entered date...")
time.sleep(2)

try:
    date(entered_year, entered_month, entered_day)
except:
    exit("- Error: Invalid entered date!")

if (current_year < entered_year or
        (current_year == entered_year and current_month <= entered_month and current_day < entered_day)):
    exit("- Error: The entered date must be less than the current date!")

# positive result starts here
print("- The entered date is correct!")
time.sleep(1)
print(f"- Today's date is {current_day}.{current_month}.{current_year}.")
time.sleep(1)

# age calculation
age_difference = current_year - entered_year
month_difference = abs(current_month - entered_month)
day_difference = abs(current_day - entered_day)


def calculate_age():

    if age_difference == 0 and month_difference == 0:
        if day_difference == 0:
            return f'- Today is the birthday!'
        elif day_difference == 1:
            return f'- The age is {day_difference} day.'
        else:
            return f'- The age is {day_difference} days.'

    elif age_difference == 0 and month_difference == 1 and current_day < entered_day:
        return f'- The age is {30 - entered_day + current_day} days.'

    elif age_difference == 0 and current_month > entered_month:
        if month_difference == 1:
            return f'- The age is {month_difference} month.'
        else:
            return f'- The age is {month_difference} months.'

    elif current_month < entered_month:
        age = age_difference - 1
        if age == 0:
            return f'- The age is {12 - entered_month + current_month} months.'
        elif age == 1:
            return f'- The age is {age} year.'
        else:
            return f'- The age is {age} years.'

    elif age_difference == 1:
        return f'- The age is {age_difference} year.'

    elif month_difference == 0 and current_day < entered_day:
        age = age_difference - 1
        return f'- The age is {age} years.'

    elif month_difference == 0 and current_day > entered_day:
        age = age_difference + 1
        return f'- The age is {age} years.'

    else:
        return f'- The age is {age_difference} years.'


print(calculate_age())
