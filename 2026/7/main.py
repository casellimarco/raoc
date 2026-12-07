from functools import lru_cache
from aocd import data

instructions = {}
for instruction in data.splitlines():
    key, ins = instruction.split(maxsplit=1)
    instructions[key] = ins

@lru_cache
def get_value(key):
    instruction = instructions[key]
    if "is at" in instruction:
        return map(int, instruction.rsplit(maxsplit=1)[-1].split(","))
    if "from" in instruction:
        _, x_y, _, key2 = instruction.split()
        d1, d2 = map(int, x_y.split(        ","))
        x2, y2 = get_value(key2)
        return x2+d1, y2+d2
    if "between" in instruction:
        _, _, key2, _, key3 = instruction.split()
        x2, y2 = get_value(key2)
        x3, y3 = get_value(key3)
        return (x2+x3)/2, (y2+y3)/2
    raise ValueError


print("Part 1:", get_value("SHOVEL"))

