import sys
import os
# Adjust Import Paths
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
# Import Utilities
from utilities.read_file_as_str_list import file_as_list_of_strings
from utilities.read_file_as_list_of_ints import file_as_list_of_ints

# Substitue test/real to switch inputs
data_set = 'real'
data = file_as_list_of_strings(f'{data_set}_input.txt')

# Puzzle
def solve():
    appearance_dict={}
    for line in data:
        appearance_dict[line] = appearance_dict.get(line,0) +1

    highest_appearances = [int(x) for x in sorted(appearance_dict, key=lambda k: appearance_dict[k], reverse=True)[:3]]
    result = 1
    for number in highest_appearances:
        result *= number
    print (result)


solve()