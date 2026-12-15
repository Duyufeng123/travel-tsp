"""Genetic Algorithm for the Traveling Salesman Problem."""

import random

from .distance import tour_length


def solve_ga(dist, pop_size=100, generations=300, cx_prob=0.8, mut_prob=0.2):
    n = len(dist)
    if n <= 2:
        order = list(range(n))
        return order, tour_length(order, dist)

    population = [random.sample(range(n), n) for _ in range(pop_size)]
    best = min(population, key=lambda p: tour_length(p, dist))

    for _ in range(generations):
        # Tournament selection
        def select():
            k = random.sample(population, 3)
            return min(k, key=lambda p: tour_length(p, dist))

        new_population = [best[:]]

        while len(new_population) < pop_size:
            p1 = select()
            p2 = select()

            # Partially matched crossover (PMX)
            if random.random() < cx_prob:
                a, b = sorted(random.sample(range(n), 2))
                child = _pmx(p1, p2, a, b)
            else:
                child = p1[:]

            # Swap mutation
            if random.random() < mut_prob:
                i, j = random.sample(range(n), 2)
                child[i], child[j] = child[j], child[i]

            new_population.append(child)

        population = new_population
        current_best = min(population, key=lambda p: tour_length(p, dist))
        if tour_length(current_best, dist) < tour_length(best, dist):
            best = current_best

    return best, tour_length(best, dist)


def _pmx(p1, p2, a, b):
    n = len(p1)
    child = [None] * n
    child[a:b + 1] = p1[a:b + 1]

    for i in range(a, b + 1):
        val = p2[i]
        if val not in child:
            pos = i
            while child[pos] is not None:
                pos = p2.index(p1[pos])
            child[pos] = val

    for i in range(n):
        if child[i] is None:
            child[i] = p2[i]

    return child