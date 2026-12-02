from aocd import data
from collections import deque

waypoints = "roygbv"
rotated = deque(waypoints)

distance = {}
for waypoint in waypoints:
    rotated.rotate(-1)
    distance.update({(waypoint, t):d for d, t in enumerate(rotated, start=1)})

def compute_distance(robot):
    d = 0
    for path in zip(["r"] + robot, robot):
        d += distance[path]
    return d

robot = list(data)
print("part 1:", compute_distance(robot))

order = {c:p for p,c in enumerate(waypoints[0]+waypoints[:0:-1])}
robot.sort(key=lambda c: order[c])
print("part 2:", compute_distance(robot))
