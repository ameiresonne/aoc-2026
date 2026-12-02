from shared import get_input
from part_1 import find_distance

puzzle_input = get_input(2, 2026)

def rearrange_program(program):
    SORT_ORDER = {'r': 0, 'v': 1, 'b': 2, 'g':3, 'y': 4, 'o': 5}
    program_list = list(program)
    program_list.sort(key=lambda val: SORT_ORDER[val])
    return program_list

print(find_distance(rearrange_program(puzzle_input)))