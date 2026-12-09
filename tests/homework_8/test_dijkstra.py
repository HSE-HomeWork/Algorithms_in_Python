"""Тесты для алгоритма Дейкстры."""

from collections.abc import Hashable
from copy import deepcopy
from math import inf

import pytest

from homework_8.dijkstra import dikstra


@pytest.mark.parametrize(
    ("graph", "start", "expected"),
    [
        pytest.param(
            {0: [None]},
            0,
            {0: 0},
            id="single-vertex",
        ),
        pytest.param(
            {
                0: [None, 7],
                1: [7, None],
            },
            0,
            {0: 0, 1: 7},
            id="single-edge",
        ),
        pytest.param(
            {
                0: [None, 4, None, None],
                1: [4, None, 3, None],
                2: [None, 3, None, 2],
                3: [None, None, 2, None],
            },
            0,
            {0: 0, 1: 4, 2: 7, 3: 9},
            id="linear-chain",
        ),
        pytest.param(
            {
                0: [None, 10, 2, None],
                1: [10, None, 3, None],
                2: [2, 3, None, 4],
                3: [None, None, 4, None],
            },
            0,
            {0: 0, 1: 5, 2: 2, 3: 6},
            id="shorter-indirect-path",
        ),
        pytest.param(
            {
                0: [None, 2, 2, None],
                1: [2, None, None, 3],
                2: [2, None, None, 3],
                3: [None, 3, 3, None],
            },
            0,
            {0: 0, 1: 2, 2: 2, 3: 5},
            id="multiple-equal-shortest-paths",
        ),
        pytest.param(
            {
                0: [None, 0, 10],
                1: [0, None, 4],
                2: [10, 4, None],
            },
            0,
            {0: 0, 1: 0, 2: 4},
            id="zero-weight-edge",
        ),
        pytest.param(
            {
                0: [None, 4, None, None, None],
                1: [4, None, None, None, None],
                2: [None, None, None, 1, None],
                3: [None, None, 1, None, None],
                4: [None, None, None, None, None],
            },
            0,
            {
                0: 0,
                1: 4,
                2: inf,
                3: inf,
                4: inf,
            },
            id="disconnected-components",
        ),
        pytest.param(
            {
                0: [None, None, None],
                1: [None, None, None],
                2: [None, None, None],
            },
            0,
            {0: 0, 1: inf, 2: inf},
            id="all-isolated-vertices",
        ),
        pytest.param(
            {
                0: [None, 4, None],
                1: [4, None, 3],
                2: [None, 3, None],
            },
            1,
            {0: 4, 1: 0, 2: 3},
            id="start-in-middle",
        ),
        pytest.param(
            {
                0: [None, 3, 10],
                1: [None, None, 2],
                2: [None, None, None],
            },
            0,
            {0: 0, 1: 3, 2: 5},
            id="directed-graph",
        ),
        pytest.param(
            {
                "B": [None, 4, 1],
                "A": [4, None, 2],
                "C": [1, 2, None],
            },
            "A",
            {"A": 0, "B": 3, "C": 2},
            id="string-vertex-identifiers",
        ),
        pytest.param(
            {
                10: [None, 2, None],
                -5: [2, None, 3],
                20: [None, 3, None],
            },
            10,
            {10: 0, -5: 2, 20: 5},
            id="negative-and-sparse-identifiers",
        ),
        pytest.param(
            {
                0: [0, 2],
                1: [2, 0],
            },
            0,
            {0: 0, 1: 2},
            id="self-loops",
        ),
        pytest.param(
            {
                0: [None, 10**12],
                1: [10**12, None],
            },
            0,
            {0: 0, 1: 10**12},
            id="large-edge-weight",
        ),
    ],
)
def test_dijkstra_returns_shortest_distances(
    graph: dict[Hashable, list[int | None]],
    start: Hashable,
    expected: dict[Hashable, int | float],
) -> None:
    """Проверяет кратчайшие расстояния на графах."""
    assert dikstra(start, graph) == expected


def test_dijkstra_does_not_modify_graph() -> None:
    """Проверяет, что матрица смежности не изменяется."""
    graph = {
        0: [None, 3, 5],
        1: [3, None, 2],
        2: [5, 2, None],
    }
    original = deepcopy(graph)

    dikstra(0, graph)

    assert graph == original


def test_dijkstra_returns_all_vertices() -> None:
    """Проверяет наличие всех вершин в результате."""
    graph: dict[int, list[int | None]] = {
        0: [None, 2, None],
        1: [2, None, None],
        2: [None, None, None],
    }

    result = dikstra(0, graph)

    assert set(result) == set(graph)


def test_dijkstra_updates_shorter_path() -> None:
    """Проверяет улучшение ранее найденного расстояния."""
    graph = {
        0: [None, 2, 5, None],
        1: [2, None, None, 10],
        2: [5, None, None, 1],
        3: [None, 10, 1, None],
    }

    result = dikstra(0, graph)

    assert result == {
        0: 0,
        1: 2,
        2: 5,
        3: 6,
    }
