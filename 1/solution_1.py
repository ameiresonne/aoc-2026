from pathlib import Path

puzzle_input = (Path(__file__).parent / "input_1.txt").read_text()
#puzzle_input = (Path(__file__).parent / "test_input_1.txt").read_text()

def multiply_gizmos_contraptions_aparatuses(input):
    sorted_list = sorted(input.splitlines())
    appearance_dict = {}

    index = 0

    while index < len(sorted_list):
        value = sorted_list[index]
        count = sorted_list.count(value)

        appearance_dict[value] = count

        index = index + count

    sorted_keys = sorted(appearance_dict, key=appearance_dict.get)
    #sorted_keys = sorted(appearance_dict, key=appearance_dict.get, reverse=True)

    key1 = int(sorted_keys[0])
    key2 = int(sorted_keys[1])
    key3 = int(sorted_keys[2])

    #return sorted_keys
    return key1*key2*key3

print(multiply_gizmos_contraptions_aparatuses(puzzle_input))