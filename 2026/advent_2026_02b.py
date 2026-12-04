from aocd import data, submit
from collections import Counter
from itertools import cycle

# data = "roygbv"
# # data = "vvvvvv"
# data = "rybryb"
# data = "vrvbvg"
# data = "groovyyoyo"
# data = "roygbvroygbvroygbv"

pattern = "roygbv"
positions = {color: ind for ind, color in enumerate(pattern)}

def max_distance(current_color, available_colors):
    current_color_index = positions[current_color]

    while pattern[current_color_index] not in available_colors:
        current_color_index = (current_color_index - 1) % len(pattern)
    return pattern[current_color_index]


def extract(available_instructions, current_color):
    if len(available_instructions) == 0:
        raise StopIteration
    ai_set = set(available_instructions.keys())
    next_instruction = max_distance(current_color, ai_set)
    available_instructions[next_instruction] -= 1
    if available_instructions[next_instruction] == 0:
        del available_instructions[next_instruction]
    return next_instruction



if __name__ == "__main__":
    available_instructions = dict(Counter(data))
    print(available_instructions)
    final_pos = 0
    rearranged_program = ''
    try:
        instruction = extract(available_instructions, 'r')
        rearranged_program += instruction
    except StopIteration:
        exit('End of program')
    for pos, current_color in enumerate(cycle("roygbv")):
        if pos == 0:
            continue

        if instruction == current_color:
            try:
                instruction = extract(available_instructions, current_color)
                rearranged_program += instruction
            except StopIteration:
                final_pos = pos
                break

    print(final_pos)
    print(rearranged_program)
    submit(final_pos)


