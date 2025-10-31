# input data
ticket_number = 3986557766
str_ticket_number = str(ticket_number)

print(f'- Ticket number is {ticket_number}.')

# validation
print("- Validation of the ticket number...")
if len(str_ticket_number) % 2 != 0:
    exit("- Error: The ticket number must have even quantity of digits!")
print("- Ticket number is correct!")


# ticket number check
def lucky_ticket():
    middle_point = round(int(len(str_ticket_number)) / 2)
    first_half = str_ticket_number[:middle_point]
    second_half = str_ticket_number[middle_point:]

    # sum of digits in the first half (while)
    start = 0
    i = 0
    sum_first_half = 0

    while start < middle_point:
        n = int(str_ticket_number[i])
        sum_first_half += n
        i += 1
        start += 1

    print(f'- The first half equals {sum_first_half}.')

    # sum of digits in the second half (for)
    sum_second_half = 0

    for digit in second_half:
        sum_second_half += int(digit)

    print(f'- The second half equals {sum_second_half}.')

    # comparison
    if sum_first_half != sum_second_half:
        return f'- Ticket is not lucky.'
    return f'- Ticket is lucky!'


print(lucky_ticket())

# Alternative solution
# a,b,c,d,e,f = input()
# if (int(a) + int(b) + int(c)) == (int(d) + int(e) + int(f)):
#     print("Lucky!")
# else:
#     print("Not lucky.")
