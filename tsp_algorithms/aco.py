"""Ant Colony Optimization for the Traveling Salesman Problem."""

import random
import numpy as np

from .distance import tour_length


def solve_aco(dist, iterations=200, ants=30, alpha=1.0, beta=5.0, rho=0.3, q=100.0):
    n = len(dist)
    if n <= 2:
        order = list(range(n))
        return order, tour_length(order, dist)

    # Avoid division by zero
    eps = 1e-9
    eta = 1.0 / (dist + eps)

    pheromone = np.ones((n, n), dtype=float)

    best_order = list(range(n))
    best_len = tour_length(best_order, dist)

    for _ in range(iterations):
        all_tours = []

        for _ in range(ants):
            start = random.randrange(n)
            visited = [start]
            available = set(range(n)) - {start}

            while available:
                current = visited[-1]
                probs = []
                candidates = list(available)
                for nxt in candidates:
                    probs.append(
                        (pheromone[current][nxt] ** alpha) * (eta[current][nxt] ** beta)
                    )
                total = sum(probs)
                if total <= 0:
                    nxt = random.choice(candidates)
                else:
                    r = random.random() * total
                    acc = 0.0
                    nxt = candidates[-1]
                    for cand, p in zip(candidates, probs):
                        acc += p
                        if acc >= r:
                            nxt = cand
                            break

                visited.append(nxt)
                available.remove(nxt)

            length = tour_length(visited, dist)
            all_tours.append((visited, length))

            if length < best_len:
                best_len = length
                best_order = visited

        # Evaporation
        pheromone *= (1.0 - rho)

        # Deposit
        for tour, length in all_tours:
            deposit = q / (length + eps)
            for i in range(n):
                a = tour[i]
                b = tour[(i + 1) % n]
                pheromone[a][b] += deposit
                pheromone[b][a] += deposit

    return best_order, best_len