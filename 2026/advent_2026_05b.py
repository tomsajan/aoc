from aocd import data, submit
from queue import Queue

# Part 2 changes:
#   - any number of presses (not just 3)
#   - the screen shows at most 4 digits; a press that would make the value
#     longer than 4 digits does nothing (value stays the same)

EXAMPLE_INPUT = "[9] [*9] [/2] [1->9] [oct] [bksp]"
EXAMPLE_BUTTONS = ["9", "*9", "/2", "1->9", "oct", "bksp"]

# Single button presses from part 1 - all still fit in 4 digits, so still valid
PRESS_EXAMPLES = {
    ("3", 0): 3,
    ("3", 3): 33,
    ("*11", 0): 0,
    ("*11", 123): 1353,
    ("/7", 118): 16,
    ("/7", 16): 2,
    ("1->8", 101): 808,
    ("0->8", 0): 8,
    ("oct", 123): 173,
    ("oct", 173): 255,
    ("bksp", 26): 2,
    ("bksp", 2): 0,
    ("bksp", 0): 0,
}

# New in part 2: 4-digit limit
CAP_EXAMPLES = {
    ("*2", 4096): 8192,
    ("*2", 8192): 8192,  # would be 16384 (5 digits) -> no effect
}

# Sum of every distinct number reachable with any number of presses
EXAMPLE_SUM = 35332647


def parse(data):
    """'[9] [*9] [1->9]' -> ['9', '*9', '1->9']"""
    return data.replace("[", " ").replace("]", " ").split()


# --- copied from part a ---

def press(button, value):
    if button == "bksp":
        value = value[:-1]
        if not value:
            return '0'
        return value

    if button == "oct":
        candidate = str(oct(int(value)))[2:]
        if len(candidate) > 4:
            return value
        else:
            return candidate

    if '->' in button:
        from_, to_ = button.split('->')
        return value.replace(from_, to_)

    if button.startswith('/'):
        divider = button.lstrip('/')
        return str(int(value) // int(divider))

    if button.startswith('*'):
        multiplier = button.lstrip('*')
        candidate =  str(int(value) * int(multiplier))
        if len(candidate) > 4:
            return value
        else:
            return candidate

    if value == '0':
        return button
    else:
        candidate = value + button
        if len(candidate) > 4:
            return value
        else:
            return candidate


def reachable(buttons):
    queue = Queue()
    reachable_numbers = set()
    queue.put('0')

    while not queue.empty():
        item = queue.get()

        reachable_numbers.add(int(item))
        for button in buttons:
            new_value = press(button, item)
            if int(new_value) not in reachable_numbers:
                queue.put(new_value)

    return reachable_numbers

# --- end of part a code ---


def solve(data):
    return sum(reachable(parse(data)))


def test():
    assert parse(EXAMPLE_INPUT) == EXAMPLE_BUTTONS
    # press() works on the displayed string, so compare strings exactly
    for (button, value), expected in (PRESS_EXAMPLES | CAP_EXAMPLES).items():
        got = press(button, str(value))
        assert got == str(expected), f"[{button}] on {value!r}: got {got!r}, expected {str(expected)!r}"
    got = solve(EXAMPLE_INPUT)
    assert got == EXAMPLE_SUM, f"got {got}, expected {EXAMPLE_SUM}"


if __name__ == "__main__":
    test()
    solution = solve(data)
    print(solution)
    submit(solution)
