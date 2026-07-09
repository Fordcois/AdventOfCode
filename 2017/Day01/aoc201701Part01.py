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
data.append(data[0])



# Puzzle
def solve():
    total = 0
    for index,number in enumerate(data):
        if index < (len(data)-1):
            if number == data[index+1]:
                total += int(number)

    print (f"Total is: {total}")




    return


solve()