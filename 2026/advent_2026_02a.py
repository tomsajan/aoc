from aocd import data, submit
# from collections import Counter
from itertools import cycle

# data = "roygbv"
# data = "vvvvvv"
# data = "obbvb"

def program_walker(data):
    for marker in data:
        yield marker

if __name__ == "__main__":
    ins_gen = program_walker(data)
    final_pos = 0
    instruction = next(ins_gen)
    for pos, wp in enumerate(cycle("roygbv")):
        if pos == 0:
            continue


        if instruction == wp:
            try:
                instruction = next(ins_gen)
            except StopIteration:
                final_pos = pos
                break
    print(final_pos)
    submit(final_pos)


