def dfs(graph, start, visited=None):
    if visited is None:
        visited = set()   # track visited nodes

    if start not in visited:
        print(start, end=" ")
        visited.add(start)

        for neighbor in graph[start]:
            dfs(graph, neighbor, visited)

graph = {
    'A': ['B', 'E'],
    'B': ['C', 'D'],
    'C': [],
    'D': [],
    'E': ['F'],
    'F': []
}
dfs(graph, 'A')