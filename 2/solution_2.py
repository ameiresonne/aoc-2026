from pathlib import Path
from itertools import cycle

puzzle_input = (Path(__file__).parent / "input_2.txt").read_text()


def find_distance(program):
    pattern = ['r','o','y','g','b','v']
    program_list = list(program)
    total_distance_traveled = 0
    index = 0

    for instruction in program_list:
        instruction_index = pattern.index(instruction)
        if instruction_index > index:
            distance_traveled = instruction_index - index
            total_distance_traveled += distance_traveled
            index = instruction_index
        else:
            distance_traveled = len(pattern) - index + instruction_index
            total_distance_traveled += distance_traveled
            index = instruction_index

    return total_distance_traveled

print(find_distance(puzzle_input))

def rearrange_program(program):
    SORT_ORDER = {'r': 0, 'v': 1, 'b': 2, 'g':3, 'y': 4, 'o': 5}
    program_list = list(program)
    program_list.sort(key=lambda val: SORT_ORDER[val])
    return program_list

print(find_distance(rearrange_program(puzzle_input)))