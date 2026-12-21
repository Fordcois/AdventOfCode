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

    password_start += 100000000000000
    print (f' Seed: {seed} // Password Start: {password_start} // Password Length: {password_length}')

def one_hop(n):
    steps = 0
    length = len(seed)
    while length < n:
        steps += 1
        previous_length = length
        length = length + steps
    y = n - previous_length
    return steps + (steps - y)


def letter_at(n):
    while n > len(seed):
        n = one_hop(n)
    return seed[n - 1]

# Puzzle
def solve():

    parse_inputs()
    password = []
    for i in range(password_start,password_start+password_length):
        password.append(letter_at(i))
    print (''.join(password))

    return

solve()