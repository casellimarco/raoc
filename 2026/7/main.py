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


import pulp
model = pulp.LpProblem()

@lru_cache(maxsize=None)
def construct_variables(key):
    var_x = model.add_variable(f"{key}_x")
    var_y = model.add_variable(f"{key}_y")
    return var_x, var_y

for instruction in data.splitlines(): 
    key, ins = instruction.split(maxsplit=1)
    var_x, var_y = construct_variables(key)
    if "is at" in instruction:
        x,y = map(int, instruction.rsplit(maxsplit=1)[-1].split(","))
        model+=var_x==x
        model+=var_y==y
    if "from" in instruction:
        _, x_y, _, key2 = ins.split()
        var_x2, var_y2 = construct_variables(key2)
        dx, dy = map(int, x_y.split(","))
        model+=var_x==var_x2+dx
        model+=var_y==var_y2+dy
    if "between" in instruction:
        _, _, key2, _, key3 = ins.split()
        var_x2, var_y2 = construct_variables(key2)
        var_x3, var_y3 = construct_variables(key3)
        model+=var_x==(var_x2+var_x3)/2
        model+=var_y==(var_y2+var_y3)/2

res = model.solve(pulp.HiGHS(msg=False)) 
x,y = construct_variables("X")
print("Part 2:", x.value(), y.value())