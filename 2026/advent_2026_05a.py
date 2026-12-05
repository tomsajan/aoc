from aocd import data, submit
from queue import Queue

EXAMPLE_INPUT = "[9] [*9] [/2] [1->9] [oct] [bksp]"
EXAMPLE_BUTTONS = ["9", "*9", "/2", "1->9", "oct", "bksp"]

# Single button presses from the button descriptions: (button, shown value) -> new value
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

# Every number reachable in at most 3 presses with the example buttons,
# with the example button sequence the puzzle gives for it
EXAMPLE_REACHABLE = {
    0: [],
    1: ["9", "oct", "bksp"],
    2: ["9", "/2", "/2"],
    4: ["9", "/2"],
    5: ["9", "oct", "/2"],
    8: ["9", "*9", "bksp"],
    9: ["9"],
    11: ["9", "oct"],
    13: ["9", "oct", "oct"],
    36: ["9", "/2", "*9"],
    40: ["9", "*9", "/2"],
    49: ["9", "9", "/2"],
    81: ["9", "*9"],
    89: ["9", "*9", "1->9"],
    99: ["9", "9"],
    119: ["9", "oct", "9"],
    121: ["9", "*9", "oct"],
    143: ["9", "9", "oct"],
    729: ["9", "*9", "*9"],
    819: ["9", "*9", "9"],
    891: ["9", "9", "*9"],
    999: ["9", "9", "9"],
}
EXAMPLE_SUM = 4268





def parse(data):
    """'[9] [*9] [1->9]' -> ['9', '*9', '1->9']"""
    return data.replace("[", " ").replace("]", " ").split()


def press(button, value):
    if button == "bksp":
        value = value[:-1]
        if not value:
            return '0'
        return value

    if button == "oct":
        return str(oct(int(value)))[2:]

    if '->' in button:
        from_, to_ = button.split('->')
        return value.replace(from_, to_)

    if button.startswith('/'):
        divider = button.lstrip('/')
        return str(int(value) // int(divider))

    if button.startswith('*'):
        multiplier = button.lstrip('*')
        return str(int(value) * int(multiplier))

    return button if value == '0' else value + button


def reachable(buttons, presses=3):
    queue = Queue()
    reachable_numbers = set()
    queue.put({'presses': 0, 'value': '0'})

    while not queue.empty():
        item = queue.get()
        if item["presses"] <= presses:
            reachable_numbers.add(int(item["value"]))
        else:
            break
        for button in buttons:
            new_value = press(button, item['value'])
            queue.put({'presses': item['presses'] + 1, 'value': new_value})

    return reachable_numbers



def solve(data):
    return sum(reachable(parse(data)))


def test():
    assert parse(EXAMPLE_INPUT) == EXAMPLE_BUTTONS
    # press() works on the displayed string, so compare strings exactly
    # (the screen shows "3", not "03")
    for (button, value), expected in PRESS_EXAMPLES.items():
        got = press(button, str(value))
        assert got == str(expected), f"[{button}] on {value!r}: got {got!r}, expected {str(expected)!r}"
    for expected, sequence in EXAMPLE_REACHABLE.items():
        value = "0"
        for button in sequence:
            value = press(button, value)
        assert value == str(expected), f"{sequence}: got {value!r}, expected {str(expected)!r}"
    got = reachable(EXAMPLE_BUTTONS)
    assert got == set(EXAMPLE_REACHABLE), f"missing {set(EXAMPLE_REACHABLE) - got}, extra {got - set(EXAMPLE_REACHABLE)}"
    assert solve(EXAMPLE_INPUT) == EXAMPLE_SUM


if __name__ == "__main__":
    test()
    solution = solve(data)
    print(solution)
    submit(solution)
