# input data
binary_value_1 = 110100
binary_value_2 = 110011

print(f'- The first binary number is {binary_value_1}')
print(f'- The second binary number is {binary_value_2}')

# calculations
if isinstance(binary_value_1, str) is True:
    decimal_value_1 = int(binary_value_1, 2)  # base=2 means that the given number represented as binary
else:
    decimal_value_1 = int(str(binary_value_1), 2)

if isinstance(binary_value_2, str) is True:
    decimal_value_2 = int(binary_value_2, 2)
else:
    decimal_value_2 = int(str(binary_value_2), 2)

sum_decimal = decimal_value_1 + decimal_value_2

print(f"- Sum of these two binary numbers equals {format(sum_decimal, 'b')}")
