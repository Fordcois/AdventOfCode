import sys
import os
# Adjust Import Paths
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
# Import Utilities
from utilities.read_file_as_str_list import file_as_list_of_strings

import re
combined = r'\\|\"'

# Substitue test/real to switch inputs
data_set = 'real'
data = file_as_list_of_strings(f'{data_set}_input.txt')

# Puzzle
def solve():
    total = 0
    for line in data:
        code_length = len(line)
        line = re.sub(combined, '__', line)
        total += (len(line)+2)-code_length
    print (total)
    return

solve()
