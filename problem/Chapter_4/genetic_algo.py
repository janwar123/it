import random

# Parameters
POPULATION_SIZE = 10
CHROMOSOME_LENGTH = 8
GENERATIONS = 20
MUTATION_RATE = 0.1


# Create a random chromosome
def create_chromosome():
    return [random.randint(0, 1) for _ in range(CHROMOSOME_LENGTH)]


# Create initial population
def create_population():
    return [create_chromosome() for _ in range(POPULATION_SIZE)]


# Calculate fitness
def fitness(chromosome):
    return sum(chromosome)


# Selection
def selection(population):
    population.sort(key=fitness, reverse=True)

    # Select the two best chromosomes
    return population[0], population[1]


# Crossover
def crossover(parent1, parent2):
    point = random.randint(1, CHROMOSOME_LENGTH - 1)

    child1 = parent1[:point] + parent2[point:]
    child2 = parent2[:point] + parent1[point:]

    return child1, child2


# Mutation
def mutation(chromosome):
    for i in range(CHROMOSOME_LENGTH):
        if random.random() < MUTATION_RATE:
            chromosome[i] = 1 - chromosome[i]

    return chromosome


# Genetic Algorithm
population = create_population()

for generation in range(GENERATIONS):

    # Find best chromosome
    best = max(population, key=fitness)

    print(
        "Generation:", generation + 1,
        "Best:", best,
        "Fitness:", fitness(best)
    )

    # Selection
    parent1, parent2 = selection(population)

    # Create new population
    new_population = []

    while len(new_population) < POPULATION_SIZE:

        # Crossover
        child1, child2 = crossover(parent1, parent2)

        # Mutation
        child1 = mutation(child1)
        child2 = mutation(child2)

        new_population.append(child1)

        if len(new_population) < POPULATION_SIZE:
            new_population.append(child2)

    population = new_population


# Final answer
best = max(population, key=fitness)

print("\nFinal Best Chromosome:", best)
print("Final Fitness:", fitness(best))