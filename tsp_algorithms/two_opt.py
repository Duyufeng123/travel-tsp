"""2-opt local search for the Traveling Salesman Problem."""

from .distance import tour_length


def solve_two_opt(dist, max_iter=1000):
    n = len(dist)
    if n <= 2:
        order = list(range(n))
        return order, tour_length(order, dist)

    # Nearest-neighbour initial tour
    order = [0]
    remaining = set(range(1, n))
    while remaining:
        cur = order[-1]
        nxt = min(remaining, key=lambda j: dist[cur][j])
        order.append(nxt)
        remaining.remove(nxt)

    best_len = tour_length(order, dist)
    improved = True
    it = 0

    while improved and it < max_iter:
        improved = False
        it += 1

        for i in range(1, n - 1):
            for j in range(i + 1, n):
                a = order[i - 1]
                b = order[i]
                c = order[j]
                d = order[(j + 1) % n]

                delta = dist[a][c] + dist[b][d] - dist[a][b] - dist[c][d]

                if delta < -1e-9:
                    order[i:j + 1] = reversed(order[i:j + 1])
                    best_len += delta
                    improved = True
                    break

            if improved:
                break

    return order, tour_length(order, dist)