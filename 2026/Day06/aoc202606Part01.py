import sys
import os
# Adjust Import Paths
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
# Import Utilities
from utilities.read_file_as_str_list import file_as_list_of_strings

# Substitue test/real to switch inputs
data_set = 'real'
data = file_as_list_of_strings(f'{data_set}_input.txt')

def remove_layer(exclude_list=[]):
    connection_dict={}
    for line in data:
            left_number,connections = line.split("-")
            connections = connections.split(',')
            if left_number not in exclude_list:
                connection_dict[left_number] = connection_dict.get(left_number, set())
                for connection_point in connections:
                    if connection_point not in exclude_list:
                        # Add Both Variations
                        connection_dict[left_number].add(connection_point)
                        # Add the Reverse
                        connection_dict[connection_point] = connection_dict.get(connection_point, set())
                        connection_dict[connection_point].add(left_number)


    outer_layers = [x for x in connection_dict if len(connection_dict[x]) in [2,3 ]]
    if len(connection_dict) == 1 or len(outer_layers) ==0:
        return list(connection_dict)[0]  
    else:
        return remove_layer(exclude_list+outer_layers)
        
# Puzzle
def solve():
    print(remove_layer())
    return

solve()