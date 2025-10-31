# input data
text = 'Hello, World!'

print(f"- Text is '{text}'.")

# print(text.swapcase()) - ready function

# calculations
result = ""

for char in text:
    if char.isupper() is True:
        result += char.lower()
    else:
        result += char.upper()

print(f"- After case inversion, result is '{result}'.")
