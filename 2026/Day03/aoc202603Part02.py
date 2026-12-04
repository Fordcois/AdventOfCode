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

def is_square(top_left, top_right,tree_list):

    x_diff = top_right[1] - top_left[1]   
    y_diff = top_right[0] - top_left[0]   
    bottom_right = (top_right[0] + x_diff, top_right[1] - y_diff)
    bottom_left = (top_left[0] + x_diff, top_left[1] - y_diff)
    return bottom_right in tree_list and bottom_left in tree_list

def solve():
    found_trees=0
    line_length = len(data[0])

    tree_locs=[]
    # Find All Trees in Grid
    for y in range(len(data)):
        for x in range(line_length):
            if data[y][x]=='#':
                    tree_locs.append((y,x))

    tree_set = set(tree_locs)

    for tl_tree in tree_locs:
        other_trees = [[y,x] for y,x in tree_locs if y >= tl_tree[0] and x > tl_tree[1]]
        for tr_tree in other_trees:
            if is_square(tl_tree,tr_tree,tree_set):
                found_trees += 1


    print (f' Found Trees: {found_trees}')
    return

solve()