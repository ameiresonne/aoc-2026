from shared import get_input

puzzle_input = get_input(2, 2026)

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