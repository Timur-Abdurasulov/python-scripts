# input data
text = 'move track'

print(f"- Text is '{text}'")
print("- Encrypting...")


# calculations
def encrypt():
    if len(text) > 2 and len(text) % 2 == 0:

        i = 0
        n = 1
        result = ''

        while n <= len(text) / 2:
            two_letters = text[i:i + 2]
            reverse_two_letters = two_letters[::-1]
            result += reverse_two_letters
            i += 2
            n += 1

        return f"- Encrypted text is '{result}'"

    elif len(text) % 2 != 0:

        last_char = text[-1]
        new_text = text[:-1]
        i = 0
        n = 1
        result = ''

        while n <= len(new_text) / 2:
            two_letters = text[i:i + 2]
            reverse_two_letters = two_letters[::-1]
            result += reverse_two_letters
            i += 2
            n += 1

        return f"- Encrypted text is '{result + last_char}'"

    elif len(text) == 2:
        return f"- Encrypted text is '{text[::-1]}'"

    else:
        return '- Error: something went wrong!'


print(encrypt())
