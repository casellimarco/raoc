from aocd import data

acc = 2026
for l in data.splitlines():
    if "if" in l:
        l += " else acc"
    acc = eval(l[6:])

print(acc)
