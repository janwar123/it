import random


N = 4


# Calculate number of conflicts
def conflicts(state):
    count = 0

    for i in range(N):
        for j in range(i + 1, N):

            # Same row
            if state[i] == state[j]:
                count += 1

            # Same diagonal
            elif abs(state[i] - state[j]) == abs(i - j):
                count += 1

    return count


# Generate neighboring states
def get_neighbors(state):
    neighbors = []

    for col in range(N):
        for row in range(N):

            if row != state[col]:

                new_state = state.copy()
                new_state[col] = row

                neighbors.append(new_state)

    return neighbors


# Hill Climbing algorithm
def hill_climbing():

    # Generate random initial state
    current = [random.randint(0, N - 1) for _ in range(N)]

    while True:

        current_conflicts = conflicts(current)

        print(
            "Current State:",
            current,
            "Conflicts:",
            current_conflicts
        )

        # If no conflicts, solution found
        if current_conflicts == 0:
            return current

        # Generate neighbors
        neighbors = get_neighbors(current)

        # Find the neighbor with minimum conflicts
        best_neighbor = min(
            neighbors,
            key=conflicts
        )

        best_conflicts = conflicts(best_neighbor)

        # If no better neighbor exists
        if best_conflicts >= current_conflicts:

            print("Reached local maximum/minimum.")
            return None

        # Move to better state
        current = best_neighbor


# Run the algorithm
solution = hill_climbing()


if solution:
    print("\nSolution Found!")
    print("Solution:", solution)
    print("Conflicts:", conflicts(solution))
else:
    print("\nNo solution found.")