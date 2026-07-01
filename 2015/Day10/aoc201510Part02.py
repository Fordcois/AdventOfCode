import sys
import os
# Adjust Import Paths
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
# Import Utilities
from utilities.read_file_as_str_list import file_as_list_of_strings
from utilities.read_file_as_string import file_as_str
import re
# Substitue test/real to switch inputs
data_set = 'real'
data = file_as_str(f'{data_set}_input.txt')


def look_see(input):
    result = ""

    for match in re.finditer(r'(\d)\1*', input):
        group = match.group(0)
        result += str(len(group))
        result += group[0]
    return result

# Puzzle
def solve():
    number = data
    for i in range(50):
        number= look_see(number)
    print (len(number))
    return

solve()

