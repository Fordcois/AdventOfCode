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
            record.append(['FROM', [x, y], ref])
        elif match := re.search(r'^between\s+([A-Z]+)\s+and\s+([A-Z]+)', rest_of_line):
            loc_1, loc_2 = match.groups()
            record.append(['BETWEEN', loc_1, loc_2])

        instructions.append(record)
    return True

def between(loc_1, loc_2):
    x1, y1 = loc_1
    x2, y2 = loc_2
    return [int((x1 + x2) / 2), int((y1 + y2) / 2)]

def transpose(coords, transposition):
    x, y = (int(c) for c in coords)
    dx, dy = (int(t) for t in transposition)
    return [x + dx, y + dy]


def find(target):
    if target in known_locations:
        return known_locations[target]

    for line in instructions:
        if line[0] == target:
            rule = line[1]
            if rule[0] == 'FROM':
                offset, ref = rule[1], rule[2]
                result = transpose(find(ref), offset)
            elif rule[0] == 'BETWEEN':
                result = between(find(rule[1]), find(rule[2]))
            known_locations[target] = result 
            return result
                        


                    
    

def solve():
    parse_data()
    print(find('SHOVEL'))


solve()