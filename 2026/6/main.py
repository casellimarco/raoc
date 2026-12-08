from aocd import data
import networkx as nx
from math import sqrt


G = nx.Graph()

for d in data.splitlines():
    a,bs= d.split("-")
    G.add_edges_from((a,b) for b in bs.split(","))

n = int(sqrt(len(G))) - 1

corners = {c for c, v in G.degree() if v == 2}

c1 = corners.pop()
d1 = nx.descendants_at_distance(G, c1, n)
c2 = (corners & d1).pop()
d2 = nx.descendants_at_distance(G, c2, n)

print("Part 1:", int((d1 & d2).pop()))

coordinates = { "1":(47,30),"2":(29,59),"3":(56,35)}

# check ratio between unit coordinates and edge length
n1_n2 = nx.shortest_path_length(G, "1", "2")
d12 = 18**2+29**2
for i in range(n1_n2+1):
    ipo = i**2 + (n1_n2-i)**2
    if d12//ipo == d12/ipo:
        print(d12//ipo) # 1


# gps algo
circles=[]
for c, (x,y) in coordinates.items():
    d = nx.shortest_path_length(G, "2026", c)
    circle = set()
    for i in range(d+1):
        j = d-i
        circle |= {(x+i, y+j), (x+i, y-j), (x-i,y-j), (x-i,y+j)}
    circles.append(circle)

# more than one results, one is correct
# why: L1 circles are square + specific center locations
print("Part 2:" circles[0] & circles[1] & circles[2]))
