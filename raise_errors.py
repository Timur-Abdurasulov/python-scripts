import random

my_list = [27, 5, 9, 6, 8]


def remove_value(my_value):
    if my_value not in my_list:
        raise ValueError("Value must be in the given list")
    else:
        my_list.remove(my_value)
    return my_list


print(remove_value(27))
print(remove_value(27))

my_word_list = ['east', 'after', 'up', 'over', 'inside']


def organize_list(my_list):
    for item in my_list:
        assert type(item) == str, "Word list must a list of strings"
    my_list.sort()
    return my_list


print(organize_list(my_word_list))
my_new_list = [6, 3, 8, "12", 42]
print(organize_list(my_new_list))


def guess(participants):
    my_participant_dict = {}
    for participant in participants:
        my_participant_dict[participant] = random.randint(1, 9)
    if "Larry" not in my_participant_dict:
        raise KeyError("Larry is not in the dictionary")
    else:
        if my_participant_dict['Larry'] == 9:
            return True
        else:
            return False


participants = ['Cathy', 'Fred', 'Jack', 'Tom']
print(guess(participants))
