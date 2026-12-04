import sys
import os
# Adjust Import Paths
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
# Import Utilities
from utilities.read_file_as_str_list import file_as_list_of_strings

# Substitue test/real to switch inputs
data_set = 'real'
data = file_as_list_of_strings(f'{data_set}_input.txt')

def compare_strings(string_1,string_2):
    for index in range(len(string_1)):
        if (string_1[index] != string_2[index]) and ((string_1[index] !='?') and (string_2[index]!='?')):
            return False
    return True

def split_strings(input,size):
    output=[]
    word=input

    while len(word)%size != 0:
        word=word+'?'

    for i in range(0,len(word),size):
        output.append(word[i:i+size])
    return output

# Puzzle
def solve():
    total_instructions=0
    for line in data:
        for i in range(1,len(line)+1):
            string_groups = split_strings(line,i)
            if all(compare_strings(a, b) for a in string_groups for b in string_groups):
                total_instructions+= len(string_groups[0])
                break
    print (total_instructions)
    return

solve()