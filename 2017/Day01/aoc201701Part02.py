import sys
import os
# Adjust Import Paths
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
# Import Utilities
from utilities.read_file_as_string import file_as_str

# Substitue test/real to switch inputs
data_set = 'real'
data = file_as_str(f'{data_set}_input.txt')
data = list(data)

steps_forward = len(data)//2
double_data=data+data

# Puzzle
def solve():
    total = 0
    for i in range (len(data)):
            if double_data[i] == double_data[i+steps_forward]:
                total += int(double_data[i])

    print (f"Total is: {total}")




    return


solve()