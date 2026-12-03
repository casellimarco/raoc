from aocd import data
import numpy as np

forest = np.array([[c == "#" for c in row] for row in data.splitlines()])

part1 = 0
for x,y in zip(*np.where(forest)):
    for d in np.where(forest[x][y:])[0]:
        if x < x+d < forest.shape[0] and forest[x+d][y] and forest[x+d][y+d]:
            part1 += 1

print("part 1:", part1)

part2 = 0
for x1,y1 in zip(*np.where(forest)):
    for x2,y2 in zip(*np.where(forest)):
        if x1 == x2 and y1 == y2:
            continue
        dx, dy = x2 - x1, y2 - y1
        x3, y3 = x2 + dy, y2 - dx
        x4, y4 = x3 - dx, y3 - dy
        if (0 <= x3 < forest.shape[0] and 0 <= x4 < forest.shape[0] and
            0 <= y3 < forest.shape[1] and 0 <= y4 < forest.shape[1] and
            forest[x3][y3] and forest[x4][y4]):
            part2 += 1

print("part 2:", part2//4)