from collections import deque

def bidirectional(tree, start, goal):
    if start == goal:
        return [start]

    start_visited = set()
    goal_visited = set()

    start_queue = deque([start])
    goal_queue = deque([goal])

    while start_queue and goal_queue:

        # Expand from start side
        start_node = start_queue.popleft()
        start_visited.add(start_node)

        for neighbour in tree[start_node]:
            if neighbour not in start_visited:
                start_queue.append(neighbour)

            if neighbour in goal_visited:
                return start_visited, goal_visited

        # Expand from goal side
        goal_node = goal_queue.popleft()
        goal_visited.add(goal_node)

        for neighbour in tree[goal_node]:
            if neighbour not in goal_visited:
                goal_queue.append(neighbour)

            if neighbour in start_visited:
                return start_visited, goal_visited

    return None


# Example graph
un_tree = {
    'A': ['B', 'E'],
    'B': ['A', 'C', 'D'],
    'C': ['B', 'F'],
    'D': ['B'],
    'E': ['A'],
    'F': ['C']
}

# Run
print(bidirectional(un_tree, 'A', 'F'))