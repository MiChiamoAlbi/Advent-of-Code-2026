import urllib
from urllib.request import Request

import networkx as nx
import numpy as np

import sys
sys.path.insert(1, "../")
from AdventOfCode26.cookie_session import cookie

url = "https://adventofcode.com/2026/day/6/input"

req = Request(url, headers={"Cookie": "session="+cookie})
page = urllib.request.urlopen(req).read()

instructions = page.decode("utf8").split("\n")
# instructions = """7-8
# 6-9,8
# 1-4,6
# 5-7,6,2
# 9-2,4
# 3-1
# 8-3""".split("\n")

graph = {}
for i in instructions:
    if i:
        node, child = i.split("-")
        
        child = list(child.split(','))
        child = list(map(int, child))

        graph[int(node)] = child

for children in list(graph.values()):
    for child in children:
        if child not in graph:
            graph[child] = []

for node, children in list(graph.items()):
    for child in children:
        if node not in graph[child]:
            graph[child].append(node)

G = nx.Graph()

for node, children in graph.items():
    for child in children:
        G.add_edge(node, child)

G.add_nodes_from(graph)

print("ID of the light exactly in the middle of the grid:")
print(nx.center(G))

angles = []
borders = []
for node in graph:
    if len(graph[node]) == 2:
        angles.append(node)
    elif len(graph[node]) == 3:
        borders.append(node)

side = []
for node in angles:
    dist = nx.shortest_path_length(G, source=angles[0], target=node)
    side.append(dist)

m = np.zeros((sorted(side)[2]+1,sorted(side)[1]+1), dtype=np.uint32)

angles = [x for _, x in sorted(zip(side, angles))]
A = angles[0]
B = angles[1]
C = angles[3]
D = angles[2]

row = nx.shortest_path(G, source=A, target=B)
m[0,:] = row

col = nx.shortest_path(G, source=A, target=D)
m[:,0] = col

row = nx.shortest_path(G, source=D, target=C)
m[len(m[0,:])-1,:] = row

col = nx.shortest_path(G, source=B, target=C)
m[:,len(m[:,0])-1] = col

for i in range(1,len(m[:,0])-1):
    A = m[i,0]
    B = m[i,len(m[:,0])-1]
    row = nx.shortest_path(G, source=A, target=B)
    m[i,:] = row

print("Test the grid:", m[len(m[:,0])//2, len(m[0,:])//2])

target = 2026
coords = {
    1: [47, 30],
    2: [29, 59],
    3: [56, 35]
}

# target = 7
# coords = {
#     1: [11, 20],
#     2: [10, 22],
#     3: [12, 20]
# }

for k in range(4):
    rotated = np.rot90(m, k)

    for candidate in (rotated, np.fliplr(rotated)):
        actual_coords = {}

        for id, expected in coords.items():
            points = np.argwhere(candidate == id)
            actual_coords[id] = points[0]

        if len(actual_coords) != len(coords):
            continue

        first_id = next(iter(coords))
        offset = (np.array(coords[first_id]) - actual_coords[first_id])

        valid = all(
            np.array_equal(
                actual_coords[id] + offset,
                coords[id]
            )
            for id in coords
        )

        if valid:
            target_actual_coord = np.argwhere(candidate == target).tolist()[0]
            target_coord = target_actual_coord + offset
            break
    
print("Coordinates of", target, ": ", target_coord)