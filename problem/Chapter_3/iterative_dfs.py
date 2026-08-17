# Iterative Deepening DFS

def dfs_limited(tree, start, limit, visited=None):
    if visited is None:
        visited = []

    # Stop if depth limit reached
    if limit <= 0:
        return

    # Visit node
    if start not in visited:
        print(start, end=" ")
        visited.append(start)

        # Explore neighbors
        for node in tree[start]:
            dfs_limited(tree, node, limit-1, visited)


def iterative_deepening(tree, start, max_limit):
    for i in range(max_limit):
        print(f"Iteration {i+1} : ", end="")
        dfs_limited(tree, start, i+1, [])
        print()


# Example graph
tree = {
    'A': ['B', 'E'],
    'B': ['C', 'D'],
    'C': ['F'],
    'D': [],
    'E': [],
    'F': []
}

# Run the algorithm
iterative_deepening(tree, 'A', 4)