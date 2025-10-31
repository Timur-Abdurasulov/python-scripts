# input data
begin = 11
end = 20

print(f"- Prepared range of numbers: {list(range(begin, end + 1))}.")

# calculations
prepared_range = list(range(begin, end + 1))

i = 0
result = ""

while i <= len(prepared_range) - 1:

    if prepared_range[i] % 3 == 0 and prepared_range[i] % 5 == 0:
        result += "FizzBuzz" + " "

    elif prepared_range[i] % 3 == 0:
        result += "Fizz" + " "

    elif prepared_range[i] % 5 == 0:
        result += "Buzz" + " "

    else:
        result += str(prepared_range[i]) + " "

    i += 1

print(f"- Result: '{result.strip()}'.")
