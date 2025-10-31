# input data
entered_tuple = ('A', 'B', 'C')

print(f"- Entered tuple is {entered_tuple}")


# calculations
def rotate_right():
    return entered_tuple[2], entered_tuple[0], entered_tuple[1]


print(f"- When you rotate the tuple right, result is {rotate_right()}")


def rotate_left():
    return entered_tuple[1], entered_tuple[2], entered_tuple[0]


print(f"- When you rotate the tuple left, result is {rotate_left()}")
