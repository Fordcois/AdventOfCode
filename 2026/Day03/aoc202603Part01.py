import sys
import os
# Adjust Import Paths
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
# Import Utilities
from utilities.get_from_grid import grid_get
from utilities.read_file_as_array_of_str_arrays import file_as_list_of_string_arrays

# Substitue test/real to switch inputs
data_set = 'real'
data = file_as_list_of_string_arrays(f'{data_set}_input.txt')

# Puzzle

def is_square(left_y,left_x,square_size):
    return all(x == '#' for x in [
            grid_get(data,left_x,left_y), # Top Left
            grid_get(data,left_x+square_size,left_y), # Top Right
            grid_get(data,left_x,left_y+square_size), # Bottom Left
            grid_get(data,left_x+square_size,left_y+square_size), # Bottom Right
    ])

def solve():
    found_trees=0
    line_length = len(data[0])

    for y in range(len(data)):
        for x in range(line_length):
            # Scans Trees to the right
            for remaining_squares in range(x+1,line_length):
                if data[y][x]=='#' and is_square(y,x,remaining_squares-x):
                    found_trees += 1

    print (f'Found Trees: {found_trees}')
    return

solve()