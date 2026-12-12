from aocd import data

data="""acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359"""
from aocd import data

acc = 2026
for l in data.splitlines():
    if "if" in l:
        l += " else acc"
    acc = eval(l[6:])

print("Part 1:", acc)

def preprocess(line):
    line = line[6:]
    condition_fn = None
    if "if" in line:
        line, condition = line.split(" if ")
        _, cond, num = condition.split()
        num = int(num)
        if cond == ">":
            condition_fn = lambda acc: acc > num
        else: 
            condition_fn = lambda acc: acc < num
    if "acc" == line[:3]:
        _, _, num2 = line.split()
        num2 = int(num2)
        line_fn = lambda acc: acc - num2
    else:
        num2, _, _ = line.split()
        num2 = int(num2)
        line_fn = lambda acc: num2 - acc

    return line_fn, condition_fn

def invert_line(acc1, line_fn, condition_fn):
    output = set()
    acc0 = line_fn(acc1)
    if condition_fn:
        if condition_fn(acc0):
            output.add(acc0)
        if not condition_fn(acc1):
            output.add(acc1)
    else:
        output.add(acc0)
    return output

outputs = set([2026])
print(len(data.splitlines()))
for i, l in enumerate(data.splitlines()[::-1]):
    l, condition = preprocess(l)
    new_outputs = set()
    for output in outputs:
        new_outputs |= invert_line(output, l, condition)
    outputs = new_outputs
    print(i, len(outputs), end="\r")

print("Part 2:", len(outputs))
    