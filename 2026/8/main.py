from aocd import data
from math import sqrt, ceil

seed, start, length = [l.split(": ")[1] for l in data.splitlines()]
start, length, len_seed = int(start), int(length), len(seed)

def get_N(index):
    return ceil((-1 + sqrt(1 - 8*(len_seed - index)))/2)

def get_end_N(step):
    return len_seed + step*(step+1)//2

def reverse(index):
    step = get_N(index)
    end = get_end_N(step)
    return end - index + step

def origin(index):
    while index > len_seed:
        index = reverse(index)
    return index

def get_password():
    password = ""
    for i in range(start, start+length):
        password += seed[origin(i)-1]
    return password


print("Part 1:", get_password())

start += 100000000000000
print("Part 2:", get_password())
    