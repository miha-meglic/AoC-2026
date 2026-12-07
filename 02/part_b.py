import aocd
from collections import Counter

path = "roygbv"
path_1 = path[::-1]


def find_best_waypoint(cnt, waypoint):
    i = path.find(waypoint)
    order = path[i:] + path[:i]
    dist = 6
    for w in order:
        if cnt[w] > 0:
            return w, dist
        dist -= 1
    return None, 0


data = aocd.get_data(day=2)
count = Counter(data)

w = "r"
dist = 0

while True:
    w, d = find_best_waypoint(count, w)
    if w == None:
        break

    count[w] -= 1
    dist += d

aocd.submit(dist, part="b", day=2)
