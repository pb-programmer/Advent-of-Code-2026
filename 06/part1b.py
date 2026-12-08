# The boring (but working) "let a python package do the work" solution *sigh*
import networkx as nx

with open("06/input.txt") as f:
    content = f.read()

edge_list = []

for line in content.splitlines():
    tmp = line.split("-")
    node = tmp[0]
    neighbors = tmp[1].split(",")
    for n in neighbors:
        edge_list.append((node, n))

G = nx.Graph()
G.add_edges_from(edge_list)

if not nx.is_connected(G):
    print("FUUUUUu - The graph is not connected. Now I'm REALLY out of ideas!")

excentricities = nx.eccentricity(G)
min_excentricity = min(excentricities.values())
center_nodes = [node for node, ex in excentricities.items() if ex == min_excentricity]

if len(center_nodes) > 1:
    print(f"FUUUUU - multiple nodes: {', '.join(center_nodes)}")
else:
    print(f"Center node: {center_nodes[0]}")
