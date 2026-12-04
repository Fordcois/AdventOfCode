import sys
import os
# Adjust Import Paths
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
# Import Utilities
from utilities.read_file_as_string import file_as_str

# Substitue test/real to switch inputs
data_set = 'real'
data = file_as_str(f'{data_set}_input.txt')

# Puzzle
def solve():
    waypoints={
    'r':0,
    'o':1,
    'y':2,
    'g':3,
    'b':4,
    'v':5
}

    distance_travelled=0
    current_location='r'
    new_instructions=''

    for letter in ['r','v','b','g','y','o']:
        new_instructions = new_instructions+f'{letter*data.count(letter)}'


    for instruction in new_instructions:

        if waypoints[instruction] > waypoints[current_location]:
            distance_travelled += (waypoints[instruction]-waypoints[current_location])
            current_location=instruction
        else:
            distance_travelled += 6-(waypoints[current_location]-waypoints[instruction])
            current_location = instruction

    print (f'Distance Travelled: {distance_travelled}')



solve()

