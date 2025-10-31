# input data
number = 496
int_number = int(number)

print(f'- Input number is {number}.')

# calculations
print(f'- Calculating if {number} is perfect number...')

i = 1
result = 0

while i < int_number:
    if int_number % i == 0:
        result += i
    i += 1

if result == int_number:
    print(f'- Result: {number} is perfect number.')
else:
    print(f'- Result: {number} is not perfect number.')
