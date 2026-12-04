from aocd import data, submit
# from collections import Counter
from itertools import cycle

# data = "roygbv"
# data = '''#.#.#
# .....
# #.#.#
# .....
# #.#.#'''
#
# data = '''#####
# #####
# #####
# #####
# #####'''
#
# data = '''#...#..
# .......
# ..#...#
# .......
# #...#..
# .......
# ..#...#'''
def make_map(data):
    return data.splitlines()

def is_square(map, startx, starty, dim):
    if map[startx][starty] != '#':
        return False
    if map[startx][starty + dim] != '#':
        return False
    if map[startx + dim][starty] != '#':
        return False
    if map[startx + dim][starty + dim] != '#':
        return False
    return True

if __name__ == "__main__":
    map = make_map(data)
    count = 0
    map_size = len(map)
    for x in range(map_size):
        for y in range(map_size):
            for dim in range(1, min(map_size-1-x, map_size-1-y)+1):
                if is_square(map, x, y, dim):
                    count += 1
    print(count)
    submit(count)
