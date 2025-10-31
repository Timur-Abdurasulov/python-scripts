import re

my_text = "An investment in knowledge pays the best interest."


def letter_compiler(text):
    result = re.findall(r'([a-c]).', text)
    return result


print(letter_compiler(my_text))
