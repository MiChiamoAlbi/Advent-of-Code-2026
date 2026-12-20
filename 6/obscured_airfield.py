import urllib
from urllib.request import Request

import networkx as nx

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

# this solution doesn't work...

target = 2026
coord = {
    1: [47, 30],
    2: [29, 59],
    3: [56, 35]
}

# target = 7
# coord = {
#     1: [11, 20],
#     2: [10, 22],
#     3: [12, 20]
# }

sp = dict(nx.all_pairs_shortest_path(G))
A = nx.shortest_path_length(G, source=1, target=target)
B = nx.shortest_path_length(G, source=2, target=target)
C = nx.shortest_path_length(G, source=3, target=target)

def distance(p1, p2):
    return abs(p1[0]-p2[0])+abs(p1[1]-p2[1])

pos_coordinates = []
for x in range(200):
    for y in range(200):
        p = (x, y)

        if (distance(p, coord[1]) == A and
            distance(p, coord[2]) == B and
            distance(p, coord[3]) == C):
            pos_coordinates.append(p)

print("Find ", len(pos_coordinates), "couples of coordinates")
print("Coordinates of", target, ": ", pos_coordinates)

