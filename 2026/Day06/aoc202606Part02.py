import sys
import os
# Adjust Import Paths
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
# Import Utilities
from utilities.read_file_as_str_list import file_as_list_of_strings

# Substitue test/real to switch inputs
data_set = 'real'
data = file_as_list_of_strings(f'{data_set}_input.txt')

def find_id(grid,id_to_find):
    for y, row in enumerate(grid):          
        for x, light in enumerate(row):   
            if light == id_to_find:
                return (y, x)
    raise ValueError(f'{id_to_find} not in grid')

def find_needed_transposition(real_grid_location,needed_grid_location):
    ry,rx = real_grid_location        
    nx,ny = needed_grid_location      
    shift_x = nx - rx                 
    shift_y = ny - ry                 
    return shift_x, shift_y


def rotate(grid):
    return [list(row) for row in zip(*grid[::-1])]


def grids_align(grid):
    anchors={'1':(47,30), '2':(29,59), '3':(56,35)}

    # Line up ID 1:

    light_one_location=find_id(grid,'1')
    shift_x,shift_y=find_needed_transposition(light_one_location,anchors['1'])

    # Check IDs 2 and 3:
    # Move them by same shift
    for light in ['2','3']:
        y,x=find_id(grid,light)          
        moved=(x+shift_x, y+shift_y)     
        if moved != anchors[light]:
            return None
    return shift_x,shift_y

def flip(grid):
    # Mirror the grid left <-> right by reversing every row.
    return [row[::-1] for row in grid]




def solve():
    connection_dict={}
    for line in data:
            left_number,connections = line.split("-")
            connections = connections.split(',')
            for connection_point in connections:
                # Add Both Variations
                connection_dict[left_number] = connection_dict.get(left_number, set())
                connection_dict[left_number].add(connection_point)
                # Add the Reverse
                connection_dict[connection_point] = connection_dict.get(connection_point, set())
                connection_dict[connection_point].add(left_number)


    Starting_corner = [x for x in connection_dict if len(connection_dict[x])==2]
    current_location=Starting_corner[0]


    placed={current_location}
    row=[current_location]

    # Walk along the top edge to build row 0
    while True:
        candidates=[x for x in connection_dict[current_location] if x not in placed and len(connection_dict[x]) < 4]
        next_step = sorted(candidates)[0]
        row.append(next_step)
        placed.add(next_step)
        current_location=next_step
        # Reaching another corner means we've hit the end of the row
        if len(connection_dict[next_step])==2:
            break

    grid=[row]
# Build every other row from the row above it
    while len(placed) < len(connection_dict):
        new_row=[]
        for light in grid[-1]:
            below=[x for x in connection_dict[light] if x not in placed]
            new_row.append(below[0])
        placed.update(new_row)
        grid.append(new_row)



    # Try all 8 orientations
    for candidate in [grid, flip(grid)]:
        for _ in range(4):
            match = grids_align(candidate)
            if match:
                shift_x, shift_y = match
                y, x = find_id(candidate, '2026')   
                print(f'2026 is at x:{x + shift_x} y:{y + shift_y}')
                return x + shift_x, y + shift_y
            candidate = rotate(candidate)

solve()