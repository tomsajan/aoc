from aocd import data, submit
from collections import Counter

# data = """57
# 57
# 55
# 57
# 76
# 78
# 57
# 45
# 43
# 78
# 43
# 76
# 43
# 78
# 57
# 45
# 57
# 76
# 43
# 43
# 76"""

if __name__ == "__main__":
    data = data.splitlines()
    c = Counter(data)
    ids = [int(id) for id, _ in c.most_common()[-3:]]
    res = 1
    for id in ids:
        res *= id
    print(res)
    # print(c)
    submit(res)
