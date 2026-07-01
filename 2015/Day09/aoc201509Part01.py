import sys
import os
# Adjust Import Paths
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
# Import Utilities
from utilities.read_file_as_str_list import file_as_list_of_strings
import itertools
import re
from collections import defaultdict

# Substitue test/real to switch inputs
data_set = 'real'
data = file_as_list_of_strings(f'{data_set}_input.txt')

locs=defaultdict(dict)

def find_route_distance(route_arr):
    total_distance = 0
    for index,location in enumerate(route_arr[:-1]):
        next_location=route_arr[index+1]
        total_distance += locs[location][next_location]
    return total_distance
# Puzzle
def solve():
    shortest_distance = float('inf')
    # Parse Data
    for town in data:        
        start,destination,distance = re.split(r" to | = ", town)
        locs[start][destination]=int(distance)
        locs[destination][start]=int(distance)


    possible_routes = itertools.permutations(locs.keys())

    for route in possible_routes:
        route_length = find_route_distance(route)
        if route_length < shortest_distance:
            shortest_distance = route_length

    print (f" Shortest Route is: {shortest_distance}")

    return

solve()



# letters = ['a', 'b', 'c']

# for p in itertools.permutations(letters):
#     print(p)