import math
import random
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from algorithms import floyd_warshall, generate_graphs, repeated_dijkstra  # noqa: E402


@pytest.mark.parametrize("vertices,density", [(1, 0.0), (5, 0.3), (20, 0.1), (20, 0.9), (40, 0.5)])
def test_dijkstra_and_floyd_warshall_agree(vertices, density):
    random.seed(vertices * 100 + int(density * 10))
    adj_list, matrix = generate_graphs(vertices, density)
    assert repeated_dijkstra(vertices, adj_list) == floyd_warshall(vertices, matrix)


def test_known_small_graph():
    # 0 -> 1 (4), 0 -> 2 (1), 2 -> 1 (2), 1 -> 3 (5)
    inf = math.inf
    matrix = [
        [0, 4, 1, inf],
        [inf, 0, inf, 5],
        [inf, 2, 0, inf],
        [inf, inf, inf, 0],
    ]
    adj_list = {0: [(1, 4), (2, 1)], 1: [(3, 5)], 2: [(1, 2)], 3: []}
    expected = [
        [0, 3, 1, 8],
        [inf, 0, inf, 5],
        [inf, 2, 0, 7],
        [inf, inf, inf, 0],
    ]
    assert floyd_warshall(4, matrix) == expected
    assert repeated_dijkstra(4, adj_list) == expected


def test_floyd_warshall_does_not_mutate_input():
    matrix = [[0, 7], [math.inf, 0]]
    snapshot = [row[:] for row in matrix]
    floyd_warshall(2, matrix)
    assert matrix == snapshot
