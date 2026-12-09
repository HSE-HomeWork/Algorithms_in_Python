"""Тесты для поиска циклов и топологической сортировки."""

from collections.abc import Hashable
from copy import deepcopy
from itertools import pairwise

import pytest

from homework_8.dag import find_cycle, topological_sort

MIN_CYCLE_LENGTH = 2
Graph = dict[Hashable, list[Hashable]]


def get_positions(
    order: list[Hashable],
) -> dict[Hashable, int]:
    """Создаёт отображение вершин на их позиции."""
    return {vertex: index for index, vertex in enumerate(order)}


def has_valid_edges(
    graph: Graph,
    positions: dict[Hashable, int],
) -> bool:
    """Проверяет соблюдение порядка для всех рёбер."""
    return all(
        positions[source] < positions[target]
        for source, neighbors in graph.items()
        for target in neighbors
    )


def assert_valid_order(
    graph: Graph,
    order: list[Hashable] | None,
) -> None:
    """Проверяет корректность топологического порядка."""
    assert order is not None

    vertices = set(graph).union(*graph.values())
    assert len(order) == len(vertices)
    assert set(order) == vertices
    assert has_valid_edges(graph, get_positions(order))


def assert_valid_cycle(
    graph: Graph,
    cycle: list[Hashable] | None,
) -> None:
    """Проверяет корректность найденного цикла."""
    assert cycle is not None
    assert len(cycle) >= MIN_CYCLE_LENGTH
    assert cycle[0] == cycle[-1]

    for source, target in pairwise(cycle):
        assert target in graph.get(source, [])


@pytest.mark.parametrize(
    "graph",
    [
        pytest.param({}, id="empty-graph"),
        pytest.param(
            {0: [1], 1: [2], 2: []},
            id="linear-chain",
        ),
        pytest.param(
            {0: [1, 2], 1: [3], 2: [3], 3: []},
            id="diamond-and-black-edge",
        ),
        pytest.param(
            {0: [], 1: [2], 2: [], 3: []},
            id="disconnected-components",
        ),
        pytest.param(
            {0: [1, 1], 1: [2], 2: []},
            id="duplicate-edges-and-missing-key",
        ),
    ],
)
def test_acyclic_graphs(graph: Graph) -> None:
    """Проверяет топологическую сортировку DAG."""
    assert find_cycle(graph) is None
    assert_valid_order(graph, topological_sort(graph))


@pytest.mark.parametrize(
    "graph",
    [
        pytest.param({0: [0]}, id="self-loop"),
        pytest.param(
            {0: [1], 1: [2], 2: [0]},
            id="simple-cycle",
        ),
        pytest.param(
            {0: [1], 1: [2], 2: [1]},
            id="cycle-with-prefix",
        ),
        pytest.param(
            {0: [1], 1: [], 2: [3], 3: [2]},
            id="cycle-in-another-component",
        ),
    ],
)
def test_cyclic_graphs(graph: Graph) -> None:
    """Проверяет обнаружение и восстановление циклов."""
    assert topological_sort(graph) is None
    assert_valid_cycle(graph, find_cycle(graph))


def test_graph_is_not_modified() -> None:
    """Проверяет неизменность исходного графа."""
    graph: Graph = {
        0: [1, 2],
        1: [3],
        2: [3],
        3: [],
    }
    original = deepcopy(graph)

    topological_sort(graph)
    find_cycle(graph)

    assert graph == original
