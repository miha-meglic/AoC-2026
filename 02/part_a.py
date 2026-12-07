import aocd

path = "roygbv"


def calc_distance(position, target):
    path_t = path * 2
    new_pos = path_t.find(target, position + 1)
    return new_pos % len(path), new_pos - position


data = aocd.get_data(day=2)

pos = 0
dist = 0
for w in data:
    pos, dist_t = calc_distance(pos, w)
    dist += dist_t

aocd.submit(dist, part="a", day=2)
