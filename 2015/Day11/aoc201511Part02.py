import sys
import os
# Adjust Import Paths
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
# Import Utilities
from utilities.read_file_as_string import file_as_str
import string
import re

# Substitue test/real to switch inputs
data_set = 'real'
data = file_as_str(f'{data_set}_input.txt')


def increasing_straight(password):
    letters=string.ascii_lowercase+'##'
    for i in range(len(password)-3):
        pass_seq = password[i]+password[i+1]+password[i+2]
        alphabet_i = letters.index(password[i])
        alpha_seq =letters[alphabet_i]+letters[alphabet_i+1]+letters[alphabet_i+2]
        if pass_seq == alpha_seq:
            return True
    return False

def does_not_contain_i_o_l(password):
    return ('i' not in password) and ('o' not in password) and ('l' not in password)

def two_different_pairs(password):
    pairs = [m.group() for m in re.finditer(r'([A-Za-z])\1{1}', password)]
    return len(set(pairs)) >= 2
    

def valid_password(password):
    return increasing_straight(password) and does_not_contain_i_o_l(password) and two_different_pairs(password)

def get_next_letter(letter):
    if letter == 'z':
        return 'a'
    letters=string.ascii_lowercase
    letters.index(letter)
    return letters[letters.index(letter)+1]


def generate_next_potential_password(input):
    password=list(input)
    pointer=len(input)-1
    password[pointer]=get_next_letter(password[pointer])

    while password[pointer] == 'a' and pointer > 0:
        pointer -= 1
        password[pointer]=get_next_letter(password[pointer])

    return ''.join(password)

# Puzzle
def solve():
    password=generate_next_potential_password(data)
    while not valid_password(password):
        password = generate_next_potential_password(password)

    print (f"Next Valid Password is: {password}")
    password=generate_next_potential_password(password)
    while not valid_password(password):
        password = generate_next_potential_password(password)
    print (f"Next Valid Password is: {password}")






    return

solve()