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