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
def sum_numbers(text):
    return sum([int(x) for x in re.findall(r'-?\d+', text)])

def collapse_object(obj):
    if ':"red"' in obj:
        return '0'
    return str(sum_numbers(obj))

# Puzzle
def solve():
    text = data
    innermost = re.search(r'\{[^{}]*\}', text)
    while innermost:
        obj = innermost.group()
        text = text.replace(obj, collapse_object(obj), 1)
        innermost = re.search(r'\{[^{}]*\}', text)

    sum_total = sum_numbers(text)
    print (f'Total Sum: {sum_total}')
    return sum_total

solve()