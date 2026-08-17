from collections import deque

def bfs(graph, start):
    visited = set()          # to track visited nodes
    queue = deque([start])   # initialize queue with start node

    while queue:
        node = queue.popleft()   # remove first element

        if node not in visited:
            print(node, end=" ")
            visited.add(node)    # mark as visited

            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)

graph = {
    'A': ['B', 'E'],
    'B': ['C', 'D'],
    'C': [],
    'D': [],
    'E': ['F'],
    'F': []
}

bfs(graph, 'A')