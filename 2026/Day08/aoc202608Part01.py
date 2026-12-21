import sys
import os
# Adjust Import Paths
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
# Import Utilities
from utilities.read_file_as_str_list import file_as_list_of_strings

# Substitue test/real to switch inputs
data_set = 'real'
data = file_as_list_of_strings(f'{data_set}_input.txt')

def parse_inputs():
    global seed, password_start, password_length
    seed = data[0].split(': ')[1]
    password_start = int(data[1].split(': ')[1])
    password_length = int(data[2].split(': ')[1])
    print (f' Seed: {seed} // Password Start: {password_start} // Password Length: {password_length}')

def build_password(needed_password_length):
    password = seed
    step_num = 1
    # Loop

    # On each step N (starting with N=1), 
    # find the N letters that start from the Nth letter in the string, 
    # and copy those letters in the reverse order to the end of the string. 
    # So, step 1 would use just the first letter of the string, step 2 would use the 2 letters starting with the 2nd letter in the string, 
    # step 3 would use the 3 letters starting with the 3rd letter in the string, and so on.
    while len(password) < needed_password_length:
        chunk = password[step_num-1:(step_num*2)-1]
        # Reverse the chunk
        chunk = chunk[::-1]
        password += chunk
        # print (f' - {step_num} - Chunk:{chunk} - Password: {password}')
        step_num+=1
    return password





# Puzzle
def solve():
    parse_inputs()
    constructed_password_length = password_start+password_length
    constructed_password = build_password(constructed_password_length)
    discovered_password = constructed_password[password_start-1:constructed_password_length-1]
    print (f'Password: {discovered_password}')

    return

solve()