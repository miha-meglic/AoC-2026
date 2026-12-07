import aocd
from collections import Counter
from functools import reduce

data = aocd.get_data(day=1)

counts = [int(n) for n, c in Counter(data.split("\n")).most_common(3)]
prod = reduce(lambda x, y: x * y, counts)

aocd.submit(prod, part="a", day=1)
