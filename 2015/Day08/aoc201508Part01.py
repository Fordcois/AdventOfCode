import sys
import os
# Adjust Import Paths
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
# Import Utilities
from utilities.read_file_as_str_list import file_as_list_of_strings

import re
combined = r'\\\\|\\"|\\x[0-9A-Fa-f]{2}'

# Substitue test/real to switch inputs
data_set = 'real'
data = file_as_list_of_strings(f'{data_set}_input.txt')

# Puzzle
def solve():
    total = 0
    for line in data:
        code_length = len(line)
        line=line[1:-1]
        line = re.sub(combined, '_', line)
        total += (code_length-len(line))
    print (total)
    return

solve()


# The only escape sequences used are 
# \\ (which represents a single backslash), 
# \" (which represents a lone double-quote character),
# \x plus two hexadecimal characters (which represents a single character with that ASCII code).