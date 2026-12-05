from aocd import data, submit
from itertools import batched

# Examples from the puzzle text: barcode -> fewest instructions needed
EXAMPLES = {
    "rgbrgbrgbr": 3,
    "?rv": 2,
    "o??v???y": 5,
    "??bg?v??": 4,
    "??b?????": 1,
    "???": 1,
}

# The whole example list as puzzle input -> total
EXAMPLE_INPUT = "\n".join(EXAMPLES)
EXAMPLE_TOTAL = 16



def collapse(barcode, size):
    chunks = [
        ''.join(chunk).ljust(size,'?')
        for chunk in batched(barcode, size)]
    positions = [set(position) for position in zip(*chunks)]
    for position in positions:
        position.discard('?')
    # print(barcode, size, chunks, positions)
    return positions

def min_instructions(barcode):
    for instruction_length in range(1, len(barcode) + 1):
        collapsed = collapse(barcode, instruction_length)
        if all(len(position) <= 1 for position in collapsed):
            return instruction_length
    raise NotImplementedError


def solve(data):
    return sum(min_instructions(line) for line in data.splitlines())


def test():
    for barcode, expected in EXAMPLES.items():
        got = min_instructions(barcode)
        assert got == expected, f"{barcode}: got {got}, expected {expected}"
    assert solve(EXAMPLE_INPUT) == EXAMPLE_TOTAL


if __name__ == "__main__":
    test()
    print(solve(data))
    submit(solve(data))
