import sys
import os
# Adjust Import Paths
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
# Import Utilities
from utilities.read_file_as_str_list import file_as_list_of_strings
import re

# Substitue test/real to switch inputs
data_set = 'real'
data = file_as_list_of_strings(f'{data_set}_input.txt')

instructions =[]
known_locations={}
clash = []
def parse_data():

    for line in data:
        record = []
        location, rest_of_line = line.strip().split(' is ', 1)
        record.append(location)

        if rest_of_line.startswith('at '):
            coordinates = [int(x) for x in rest_of_line[3:].split(',')]
            record.append(['AT', coordinates])
            known_locations[location]=coordinates
        elif match := re.search(r'^([+-]?\d+)\s*,\s*([+-]?\d+)\s+from\s+([A-Z]+)', rest_of_line):
            x, y, ref = match.groups()
            record.append(['FROM', [int(x), int(y)], ref])
        elif match := re.search(r'^between\s+([A-Z]+)\s+and\s+([A-Z]+)', rest_of_line):
            loc_1, loc_2 = match.groups()
            record.append(['BETWEEN', loc_1, loc_2])

        instructions.append(record)
    return True

def between(loc_1, loc_2):
    x1, y1 = loc_1
    x2, y2 = loc_2
    return [(x1 + x2) / 2, (y1 + y2) / 2]

def transpose(coords, transposition, reverse=False):
    x, y = coords
    dx, dy = transposition
    if reverse:
        dx, dy = -dx, -dy
    return [x + dx, y + dy]

def other_end(known_end, midpoint):
    ex, ey = known_end
    mx, my = midpoint
    return transpose(midpoint, [mx - ex, my - ey])

def check(locations, location, value):
    # Already know it - make sure it matches, otherwise save the clash
    if location in locations:
        if locations[location] != value and clash == []:
            clash.append([location, locations[location], value])
        return False
    locations[location] = value
    return True

def solve_locations(instructions, locations):
        no_change = True
        for line in instructions:
        # At Instruction - No New Information
            if line[1][0] == 'AT':
                pass
            elif line [1][0] == 'FROM':
                location_1 = line[0]
                location_2 = line[1][2]
                transposition = line[1][1]
                # Location 1 Known
                if location_1 in locations:
                    if check(locations, location_2, transpose(locations[location_1],transposition,reverse=True)):
                        no_change = False
                # Location 2 Known
                if location_2 in locations:
                    if check(locations, location_1, transpose(locations[location_2],transposition)):
                        no_change = False

            elif line [1][0] == 'BETWEEN':
                location_1 = line[0]
                location_2 = line[1][1]
                location_3 = line[1][2]
                # Know Location 2 & 3
                if (location_2 in locations) and (location_3 in locations):
                    if check(locations, location_1, between(locations[location_2],locations[location_3])):
                        no_change = False
                # Know Location 1 & 3
                if (location_1 in locations) and (location_3 in locations):
                    if check(locations, location_2, other_end(locations[location_3],locations[location_1])):
                        no_change = False
                # Know Location 1 & 2
                if (location_1 in locations) and (location_2 in locations):
                    if check(locations, location_3, other_end(locations[location_2],locations[location_1])):
                        no_change = False

            if clash != []:
                return True

        return no_change

def get_unknown_locations():
    unknown_locations = []
    for line in instructions:
        # Left hand side
        if line[0] not in known_locations and line[0] not in unknown_locations:
            unknown_locations.append(line[0])
        # Right hand side
        if line[1][0] == 'FROM':
            if line[1][2] not in known_locations and line[1][2] not in unknown_locations:
                unknown_locations.append(line[1][2])
        elif line[1][0] == 'BETWEEN':
            if line[1][1] not in known_locations and line[1][1] not in unknown_locations:
                unknown_locations.append(line[1][1])
            if line[1][2] not in known_locations and line[1][2] not in unknown_locations:
                unknown_locations.append(line[1][2])
    return unknown_locations

def guess(location):
    clash.clear()
    test_locations = known_locations.copy()
    test_locations[location] = [1j, 1j]
    list_complete = False
    while not list_complete:
        list_complete = solve_locations(instructions, test_locations)

    new_locations = {}
    # Clash - Two Different Answers For The Same Place
    if clash != []:
        name = clash[0][0]
        value_1 = clash[0][1]
        value_2 = clash[0][2]
        diff_x = value_1[0] - value_2[0]
        diff_y = value_1[1] - value_2[1]
        if diff_x.imag != 0 and diff_y.imag != 0:
            t_x = -diff_x.real / diff_x.imag
            t_y = -diff_y.real / diff_y.imag
            new_locations[location] = [t_x, t_y]
        clash.clear()
        return new_locations

    # No Clash - Keep when calculated
    for name in test_locations:
        if name in known_locations:
            pass
        else:
            x = test_locations[name][0]
            y = test_locations[name][1]
            if x.imag == 0 and y.imag == 0:
                new_locations[name] = [x.real, y.real]
    return new_locations

def solve():

    parse_data()
    list_complete = False
    while not list_complete:
        list_complete = solve_locations(instructions, known_locations)

    while 'X' not in known_locations:
        unknown_locations = get_unknown_locations()
        print (f'Guessing Again! - {len(unknown_locations)} remaining')
        found = False
        for location in unknown_locations:
            new_locations = guess(location)
            if new_locations != {}:
                known_locations.update(new_locations)
                found = True
                break
        if not found:
            print ('Stuck!')
            return
        list_complete = False
        while not list_complete:
            list_complete = solve_locations(instructions, known_locations)

    print (int(known_locations['X'][0]), int(known_locations['X'][1]))
    print ('Done!')

solve()