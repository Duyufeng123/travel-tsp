"""Spherical distance matrix using the Haversine formula."""

import math
import numpy as np


def haversine(lat1, lng1, lat2, lng2):
    R = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lng2 - lng1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * R * math.asin(math.sqrt(a))


def build_distance_matrix(points):
    n = len(points)
    m = np.zeros((n, n), dtype=float)
    for i in range(n):
        for j in range(i + 1, n):
            d = haversine(points[i][0], points[i][1], points[j][0], points[j][1])
            m[i][j] = d
            m[j][i] = d
    return m


def tour_length(order, dist):
    n = len(order)
    return sum(dist[order[i]][order[(i + 1) % n]] for i in range(n))