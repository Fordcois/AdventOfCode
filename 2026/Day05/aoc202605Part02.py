import sys
import os
# Adjust Import Paths
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
# Import Utilities
from utilities.read_file_as_str_list import file_as_list_of_strings
from functools import partial
from itertools import product

# Substitue test/real to switch inputs
data_set = 'test'
data = file_as_list_of_strings(f'{data_set}_input.txt')

sys.setrecursionlimit(10000)

# [A]: 
# When pressed, appends A to the displayed value. 
# (If the displayed value was 0, it is replaced with A instead.) 
# So, if the screen currently shows 0, 
# pushing [3] once would change the value to 3, 
# and pushing it a second time would change the value to 33.
def append(current_val,a=5):
    if current_val ==0:
        return a
    else: 
        return int(str(current_val)+str(a))

# [*A]: 
# When pressed, multiplies the displayed value by A. 
# If the screen currently shows 0, 
# pushing [*11] once would leave the value as 0; 
# if the screen currently shows 123, 
# pushing [*11] would change the value to 1353.
def multiply(current_val,a=7):
    if current_val == 0:
        return 0
    else:
        return current_val*a


# [/A]: 
# When pressed, divides the displayed value by A, rounded down. 
# If the screen currently shows 118, 
# pushing [/7] would change the value to 16; 
# pushing [/7] again would change the value to 2.
def divide(current_val,a=3):
    return current_val//a

# [A->B]:
#  When pressed, replaces all instances of A in the displayed value with B.
#  If the screen currently shows 101, 
# pushing [1->8] would change the value to 808. 
# If the screen currently shows 0, 
# pushing [0->8] would change the value to 8.

def replace(current_val,a,b):
    a, b, current_val = str(a), str(b), str(current_val)
    return int("".join(b if x == a else x for x in current_val))

# [oct]:
#  When pressed, 
# replaces the displayed value with the digits of its octal representation.
#  If the screen currently shows 123, 
# pushing [oct] would change the value to 173; 
# pushing [oct] a second time would change the value to 255.

def to_oct(current_val):
    return int(format(current_val, 'o'))

# [bksp]: 
# When pressed, removes the rightmost digit of the displayed value. 
# (If the displayed value only had one digit, the value becomes 0 instead.)
#  If the screen currently shows 26, 
# pushing [bksp] would change the value to 2; 
# pushing [bksp] a second time would change the value to 0, 
# and pushing [bksp] again would leave the value as 0.

def bksp(current_val):
    return current_val // 10

functions_dict = {
    '[0->9]': partial(replace, a=0, b=9),
    '[5]':partial(append,a=5),
    '[1->9]': partial(replace, a=1, b=9),
    '[oct]':  to_oct,
    '[*7]': partial(multiply,a=7),
    '[bksp]': bksp,
    '[7]' :partial(append,a=7),
    '[*9]':   partial(multiply, a=9),
    '[/3]': partial(divide,a=3)
}



seen_numbers=set()

def press_buttons(current_value):

    if current_value not in seen_numbers:
        seen_numbers.add(current_value)
        for button in functions_dict:
            result = functions_dict[button](current_value)
            if len(str(result)) <= 4:
                press_buttons(result)

    #Press all buttons:
    # - If result of button press is over 5 digits
    # -     Stop
    # Otherwise: we press al buttons from this new number!

    return

# Puzzle
def solve():
    press_buttons(0)
    print (sum(seen_numbers))
    return

solve()