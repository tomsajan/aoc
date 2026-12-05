from aocd import data, submit
from itertools import batched


# Example document from the puzzle text: all lines joined form ONE barcode
EXAMPLE_INPUT = """rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r"""

# Barcode after removing the newlines (given in the puzzle text)
EXAMPLE_BARCODE = "rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"

# Fewest instructions for the example (one solution: rrovbrgogryybvro)
EXAMPLE_ANSWER = 16


def join_lines(data):
    return "".join(data.split())


def collapse(barcode, size):
    chunks = [
        ''.join(chunk).ljust(size,'?')
        for chunk in batched(barcode, size)]
    positions = [set(position) - {'?'} for position in zip(*chunks)]
    return positions

def min_instructions(barcode):
    for instruction_length in range(1, len(barcode) + 1):
        collapsed = collapse(barcode, instruction_length)
        if all(len(position) <= 1 for position in collapsed):
            return instruction_length
    assert False

def solve(data):
    return min_instructions(join_lines(data))


def test():
    assert join_lines(EXAMPLE_INPUT) == EXAMPLE_BARCODE
    got = solve(EXAMPLE_INPUT)
    assert got == EXAMPLE_ANSWER, f"got {got}, expected {EXAMPLE_ANSWER}"


if __name__ == "__main__":
    test()
    solution = solve(data)
    print(solution)
    submit(solution)
