import sys
import os
# Adjust Import Paths
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
# Import Utilities
from utilities.read_file_as_str_list import file_as_list_of_strings
from itertools import permutations

# Substitue test/real to switch inputs
data_set = 'test'
data = file_as_list_of_strings(f'{data_set}_input.txt')

happiness_map={}
def create_dictionary():
    for line in data:
        broken_line = line.split()
        first_name = broken_line[0]
        second_name = (broken_line[10])[:-1]
        value = int(('+' if broken_line[2]=='gain' else '-')+broken_line[3])
        if first_name not in happiness_map:
            happiness_map[first_name]={}
        happiness_map[first_name][second_name] = value

def find_table_happiness(table_list):
    table = table_list + (table_list[0],)
    happiness_score = 0
    for index,person in enumerate(table[:-1]):
        score = happiness_map[person][table[index+1]]
        print (f"{person} -> {table[index+1]} -> {score}")
        happiness_score += score

    return happiness_score
        
            
# Puzzle
def solve():
    create_dictionary()
    print (find_table_happiness(('David','Alice','Bob','Carol')))
    # score = max(find_table_happiness(p) for p in permutations(happiness_map))
    # print (score)
    # for p in permutations(happiness_map):

    #     find_table_happiness(p)
    
    # find_table_happiness(('Alice', 'Bob', 'Carol', 'David'))
    return True
solve()