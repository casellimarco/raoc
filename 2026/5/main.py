from aocd import data
from dataclasses import dataclass
from itertools import product

@dataclass
class Button:
    c: str

    def __call__(self, v):
        c = self.c
        if c is None:
            return v
        if c == "bksp":
            return v//10
        if c == "oct":
            maybe_v = int(oct(v)[2:])
            if maybe_v > 9999:
                return v
            return maybe_v
        if "->" in c:
            a, b = c.split("->")
            return int(str(v).replace(a,b))
        if c[0] == "/":
            a = int(c[1:])
            return v//a
        if c[0] == "*":
            a = int(c[1:])
            maybe_v = v*a
            if maybe_v > 9999:
                return v
            return maybe_v
        maybe_v = 10*v+int(c)
        if maybe_v > 9999:
            return v
        return maybe_v

buttons = [Button(None)] + [Button(c[1:-1]) for c in data.split(" ")]

part1=set()
for s in product(buttons, repeat=3):
    v = 0
    for b in s:
        v = b(v)
    part1.add(v)

print("Part 1:",sum(part1))


part2=set()
values=set([0])
while values:
    v = values.pop()
    for b in buttons[1:]:
        n = b(v)
        if not n in part2:
            values.add(n)
            part2.add(n)

print("Part 2:", sum(part2))




