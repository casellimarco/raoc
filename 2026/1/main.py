from aocd import data
from collections import Counter
from math import prod

c = Counter(data.splitlines()).most_common()

print("part 1:", prod(int(i[0]) for i in c[:3]))
print("part 2:", prod(int(i[0]) for i in c[-3:]))