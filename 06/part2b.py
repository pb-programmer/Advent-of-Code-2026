import networkx as nx
import numpy as np

file_name = "input.txt"
p_one = np.array([47, 30])
p_two = np.array([29, 59])
p_three = np.array([56, 35])
target_node = "2026"

# file_name = "example.txt"
# p_one = np.array([11, 20])
# p_two = np.array([10, 22])
# p_three = np.array([12, 20])
# target_node = "7"

with open(f"06/{file_name}") as t:
    content = t.read()
    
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
    raise ValueError("FUUUUUu - The graph is not connected. Now I'm REALLY out of ideas!")
   
print("Calculating all shortest paths")
shortes_path = dict(nx.all_pairs_shortest_path_length(G))


excentricities = nx.eccentricity(G)
min_excentricity = min(excentricities.values())
center_nodes = [node for node, ex in excentricities.items() if ex == min_excentricity]
center_node = center_nodes[0] if center_nodes else "-1"

grid_size = min_excentricity * 2 + 1  # Just a guesstimeate, adjust if we go out of bounds...
my_grid = np.array([[-1]*grid_size for _ in range(grid_size)])
center_x, center_y = grid_size // 2, grid_size // 2
print(f"Center node: {center_node} will be placed at ({center_x}, {center_y}) in a grid of size {grid_size} x {grid_size}")

my_grid[center_x, center_y] = center_node
frontier_nodes = [node for node, dist in shortes_path[center_node].items() if dist == 1]
my_grid[center_x + 1, center_y] = frontier_nodes[0] if frontier_nodes else "-1"
my_grid[center_x - 1, center_y] = frontier_nodes[1] if frontier_nodes else "-1"
my_grid[center_x, center_y + 1] = frontier_nodes[2] if frontier_nodes else "-1"
my_grid[center_x, center_y - 1] = frontier_nodes[3] if frontier_nodes else "-1"

print("Laying down grid points \"center outwards\"...")

for d in range(2, min_excentricity):
    # frontier = all points at distance d from p_one
    frontier_points = [(center_x + dx, center_y + dy) for dx in range(-d, d+1) for dy in range(-d, d+1) if abs(dx) + abs(dy) == d]
    # Get nodes at distance d from node "1" in the graph
    frontier_nodes = [node for node, dist in shortes_path[center_node].items() if dist == d]
    # For frontier_points with two already set neighbors (so not "-1"), find
    # the common neighbor from the frontier_nodes.
    for fp_x, fp_y in frontier_points:
        set_neighbors = []
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            neighbor_x = fp_x + dx
            neighbor_y = fp_y + dy
            neighbor = my_grid[neighbor_x, neighbor_y]
            if neighbor != -1:
                set_neighbors.append(str(neighbor))

        if len(set_neighbors) < 2:
            # print(f"DEBUG: SKIPPING frontier_point = {(fp_x, fp_y)}, set_neighbors = {set_neighbors}")
            continue

        common_neighbors = set(frontier_nodes)
        # print(f"DEBUG: frontier_point = {(fp_x, fp_y)}, frontier_nodes = {frontier_nodes}, set_neighbors = {set_neighbors}")
        for neighbor in set_neighbors:
            common_neighbors.intersection_update(G.neighbors(neighbor))

        if len(common_neighbors) == 1:
            com_neigh = common_neighbors.pop()
            # print(f"DEBUG: frontier_point = {(fp_x, fp_y)} resolved to common_neighbor = {com_neigh}")
            my_grid[fp_x, fp_y] = com_neigh
        else:
            pass
            # print(f"DEBUG: frontier_point = {(fp_x, fp_y)} could not be resolved, common_neighbors = {common_neighbors}")
            
    # Scan the unset frontier again (so any frontier point with value "-1"), 
    # and look for any graph neighbors, who have three already set grid neighbors themselves.
    # So we can assign this frontier point the correct node based on the only graph neighbor that is
    # currently not set in the grid
    for fp_x, fp_y in frontier_points:
        if my_grid[fp_x, fp_y] != -1:
            continue

        for node in frontier_nodes:
            if str(node) in my_grid:
                continue
            # print(f"DEBUG: Checking node = {node} for frontier_point = {(fp_x, fp_y)}")
            neighbor_x, neighbor_y = 0, 0
            neighbor = -1
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                neighbor_x = fp_x + dx
                neighbor_y = fp_y + dy
                neighbor = my_grid[neighbor_x, neighbor_y]
                if neighbor != -1:
                    break
            # We found the only set neighbor of the frontier point
            if neighbor == -1:
                continue
            if str(neighbor) not in G.neighbors(str(node)):
                continue
            # print(f"DEBUG: Found set neighbor = {neighbor} at {(neighbor_x, neighbor_y)} for frontier_point = {(fp_x, fp_y)}")
            neighbors_graph_neighbors = set(map(str, G.neighbors(str(neighbor))))
            neighbors_grid_neighbors = set()
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nnx = neighbor_x + dx
                nny = neighbor_y + dy
                n_neighbor = my_grid[nnx, nny]
                if n_neighbor != -1:
                    neighbors_grid_neighbors.add(str(n_neighbor))
            difference = neighbors_graph_neighbors - neighbors_grid_neighbors
            if len(difference) != 1:
                continue
            remaining_node = (neighbors_graph_neighbors - neighbors_grid_neighbors).pop()
            my_grid[fp_x, fp_y] = str(remaining_node)
            # print(f"DEBUG: Assigned node = {remaining_node} to frontier_point = {(fp_x, fp_y)}")

print("done")
# np.savetxt("06/debug_my_grid.txt", my_grid, fmt="%s")

# Find the current coordinate of "1", "2", and "3" to transform the array accordingly
cur_one = np.argwhere(my_grid == 1)[0]
cur_two = np.argwhere(my_grid == 2)[0]
cur_three = np.argwhere(my_grid == 3)[0]
print("Current positions of nodes:")
print(f"'1': {cur_one} => {p_one}")
print(f"'2': {cur_two} => {p_two}")
print(f"'3': {cur_three} => {p_three}")

# Test all possible affine transformations to place "1", "2", and "3" at their target coordinates
transforms = [
    np.array([[ 1,  0], [ 0,  1]]),  # 0°
    np.array([[ 0, -1], [ 1,  0]]),  # 90°
    np.array([[-1,  0], [ 0, -1]]),  # 180°
    np.array([[ 0,  1], [-1,  0]]),  # 270°

    np.array([[-1,  0], [ 0,  1]]),  # Horizontal flip
    np.array([[ 1,  0], [ 0, -1]]),  # Vertical flip
    np.array([[ 0,  1], [ 1,  0]]),  # Diagonal flip
    np.array([[ 0, -1], [-1,  0]])   # Anti-diagonal flip
]

debug_transforms = ['0°', '90°', '180°', '270°', 'Horizontal flip', 'Vertical flip', 'Diagonal flip', 'Anti-diagonal flip']

flip = None
trans = None
for i, t in enumerate(transforms):
    one_flipped = t @ cur_one
    translation = p_one - one_flipped
    two_transformed = t @ cur_two + translation
    three_transformed = t @ cur_three + translation
    # print(f"DEBUG - {debug_transforms[i]}: one_transformed = {one_flipped + translation}, two_transformed = {two_transformed}, three_transformed = {three_transformed}")
    if np.array_equal(two_transformed, p_two) and np.array_equal(three_transformed, p_three):
        print(f"GOTCHA! Transformation {debug_transforms[i]} fits!")
        flip = t
        trans = translation
        break
    
if flip is None or trans is None:
    raise ValueError("FUUUUUUUU - No valid transformation found for the given points.")

cur_target = np.argwhere(my_grid == int(target_node))[0]
target_transformed = flip @ cur_target + trans
print(f"'{target_node}' node: {','.join(map(str, target_transformed))}")