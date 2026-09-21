import sys
import os
# Adjust Import Paths
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
# Import Utilities
from utilities.read_file_as_string import file_as_str
import re

# Substitue test/real to switch inputs
data_set = 'real'
data = file_as_str(f'{data_set}_input.txt')

# Puzzle
def solve():
    matches= [int(x) for x in re.findall(r'-?\d+',data)]
    sum_total=(sum(matches))
    print (f'Total Sum: {sum_total}')
    return sum_total

solve()