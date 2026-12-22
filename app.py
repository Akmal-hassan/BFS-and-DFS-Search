
# ==========================================
# TASK 2: BFS AND DFS GRAPH SEARCH
# ==========================================

from collections import deque
import networkx as nx
import matplotlib.pyplot as plt

# 1. Create graph (8 nodes)
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': ['H'],
    'E': ['H'],
    'F': ['H'],
    'G': ['H'],
    'H': []
}

start = 'A'
goal = 'H'


# 2. Breadth-First Search (BFS)
def bfs(graph, start, goal):

    queue = deque([start])
    visited = []
    parent = {start: None}

    while queue:
        node = queue.popleft()

        if node in visited:
            continue

        visited.append(node)

        if node == goal:
            break

        for neighbor in graph[node]:
            if neighbor not in parent:
                parent[neighbor] = node
                queue.append(neighbor)

    path = []

    if goal in parent:
        current = goal
        while current is not None:
            path.append(current)
            current = parent[current]
        path.reverse()

    return visited, path


# 3. Depth-First Search (DFS)
def dfs(graph, start, goal):

    visited = []
    parent = {start: None}

    def search(node):

        visited.append(node)

        if node == goal:
            return True

        for neighbor in graph[node]:
            if neighbor not in parent:
                parent[neighbor] = node

                if search(neighbor):
                    return True

        return False

    search(start)

    path = []

    if goal in parent:
        current = goal
        while current is not None:
            path.append(current)
            current = parent[current]
        path.reverse()

    return visited, path


# 4. Execute both algorithms
bfs_order, bfs_path = bfs(graph, start, goal)
dfs_order, dfs_path = dfs(graph, start, goal)


# 5. Display results
print("=" * 45)
print("BREADTH-FIRST SEARCH (BFS)")
print("=" * 45)
print("Visiting Order:", bfs_order)
print("Final Path:", " -> ".join(bfs_path))

print("\n" + "=" * 45)
print("DEPTH-FIRST SEARCH (DFS)")
print("=" * 45)
print("Visiting Order:", dfs_order)
print("Final Path:", " -> ".join(dfs_path))


# 6. Professional graph visualization
G = nx.DiGraph(graph)

pos = {
    'A': (0, 3),
    'B': (-2, 2),
    'C': (2, 2),
    'D': (-3, 1),
    'E': (-1, 1),
    'F': (1, 1),
    'G': (3, 1),
    'H': (0, 0)
}

fig, axes = plt.subplots(1, 2, figsize=(14, 6))

for ax, order, path, title in [
    (axes[0], bfs_order, bfs_path, "BFS Traversal"),
    (axes[1], dfs_order, dfs_path, "DFS Traversal")
]:

    nx.draw_networkx_nodes(
        G, pos, ax=ax,
        node_color="skyblue",
        node_size=1400
    )

    nx.draw_networkx_labels(
        G, pos, ax=ax,
        font_size=12,
        font_weight="bold"
    )

    nx.draw_networkx_edges(
        G, pos, ax=ax,
        arrows=True,
        arrowsize=20,
        width=1.5,
        edge_color="gray"
    )

    # Highlight final path
    path_edges = list(zip(path, path[1:]))

    nx.draw_networkx_edges(
        G, pos, ax=ax,
        edgelist=path_edges,
        edge_color="red",
        width=3,
        arrows=True,
        arrowsize=22
    )

    ax.set_title(title, fontsize=15, fontweight="bold")
    ax.axis("off")

plt.suptitle(
    "Comparison of BFS and DFS Graph Search",
    fontsize=17,
    fontweight="bold"
)

plt.tight_layout()
plt.show()

print("\nTASK 2 COMPLETED SUCCESSFULLY!")
