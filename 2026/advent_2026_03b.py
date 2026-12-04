from aocd import data, submit
# from collections import Counter
from itertools import cycle

# data = '''#...#
# .....
# .....
# .....
# #...#'''
#
# data = '''.#...
# ....#
# .....
# #....
# ...#.'''
#
#
# data = '''..#..
# .....
# #...#
# .....
# ..#..'''
#
# data = '''....#..
# .......
# #......
# .......
# ......#
# .......
# ..#....'''
#
# data = '''#..#..#
# .......
# .......
# #..#..#
# .......
# .......
# #..#..#'''
#
#
# data = '''..#....
# ....#..
# .#....#
# ...#...
# #....#.
# ..#....
# ....#..'''
#
#
# data = '''#######
# #######
# #######
# #######
# #######
# #######
# #######'''

def make_map(data):
    return data.splitlines()

def is_square(map, startx, starty, dim, skew):
    try:
        if map[startx][starty+skew] != '#':  # levy horni
            return False
        if map[startx+skew][starty + dim] != '#':  # pravy horni
            return False
        if map[startx + dim-skew][starty] != '#':   # levy dolni
            return False
        if map[startx + dim][starty + dim-skew] != '#':  # pravy dolni
            return False
    except IndexError:
        return False
    return True

if __name__ == "__main__":
    map = make_map(data)
    count = 0
    map_size = len(map)
    for x in range(map_size-1):
        for y in range(map_size-1):
            for dim in range(1, map_size-1-x+1):
                for skew in range(0, dim):
                    # print(x,y,dim, skew, end=": ")
                    if is_square(map, x, y, dim, skew):
                        count += 1
                        # print("Y")
                    # else:
                    #     print("N")

    print(count)
    submit(count)
