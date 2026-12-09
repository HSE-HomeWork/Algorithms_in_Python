"""Тесты поиска компонент связности неориентированного графа."""

from collections import deque
from collections.abc import Iterable
from copy import deepcopy
from itertools import combinations

import pytest

from homework_8.graph import find_components_of_connection


def normalize(
    components: Iterable[Iterable[int]],
) -> list[tuple[int, ...]]:
    """Нормализует компоненты для сравнения без учёта порядка."""
    return sorted(
        tuple(sorted(component)) for component in components
    )


def reference_bfs(
    graph: dict[int, list[int]],
) -> list[set[int]]:
    """Находит компоненты связности независимым обходом BFS."""
    unvisited = set(graph)
    components = []

    while unvisited:
        start = next(iter(unvisited))
        components.append(
            _collect_component_bfs(graph, start, unvisited),
        )

    return components


def _collect_component_bfs(
    graph: dict[int, list[int]],
    start: int,
    unvisited: set[int],
) -> set[int]:
    """Собирает одну компоненту связности с помощью BFS."""
    component = {start}
    queue = deque([start])
    unvisited.remove(start)

    while queue:
        curr = queue.popleft()

        for neighbor in graph[curr]:
            if neighbor in unvisited:
                unvisited.remove(neighbor)
                component.add(neighbor)
                queue.append(neighbor)

    return component


def _build_graph_from_mask(
    vertices: range,
    edges: list[tuple[int, int]],
    mask: int,
) -> dict[int, list[int]]:
    """Строит неориентированный граф по битовой маске рёбер."""
    graph: dict[int, list[int]] = {
        vertex: [] for vertex in vertices
    }

    for index, (left, right) in enumerate(edges):
        if mask & (1 << index):
            graph[left].append(right)
            graph[right].append(left)

    return graph


@pytest.mark.parametrize(
    ("graph", "expected"),
    [
        pytest.param({}, [], id="empty-graph"),
        pytest.param({0: []}, [[0]], id="single-vertex"),
        pytest.param(
            {0: [], 1: [], 2: []},
            [[0], [1], [2]],
            id="isolated-vertices",
        ),
        pytest.param(
            {0: [1], 1: [0]},
            [[0, 1]],
            id="single-edge",
        ),
        pytest.param(
            {0: [1], 1: [0, 2], 2: [1]},
            [[0, 1, 2]],
            id="linear-chain",
        ),
        pytest.param(
            {
                0: [1, 2, 3],
                1: [0],
                2: [0],
                3: [0],
            },
            [[0, 1, 2, 3]],
            id="star",
        ),
        pytest.param(
            {0: [1, 2], 1: [0, 2], 2: [0, 1]},
            [[0, 1, 2]],
            id="cycle",
        ),
        pytest.param(
            {
                0: [1, 2],
                1: [0, 2],
                2: [0, 1, 3],
                3: [2],
            },
            [[0, 1, 2, 3]],
            id="cycle-with-tail",
        ),
        pytest.param(
            {0: [1], 1: [0], 2: [3], 3: [2]},
            [[0, 1], [2, 3]],
            id="two-components",
        ),
        pytest.param(
            {
                0: [1],
                2: [3],
                1: [0],
                4: [],
                3: [2],
            },
            [[0, 1], [2, 3], [4]],
            id="interleaved-components",
        ),
        pytest.param({0: [0]}, [[0]], id="self-loop"),
        pytest.param(
            {0: [1, 1, 1], 1: [0, 0]},
            [[0, 1]],
            id="duplicate-edges",
        ),
        pytest.param(
            {
                0: [1, 2],
                1: [0, 2],
                2: [0, 1],
                3: [4],
                4: [3, 5],
                5: [4],
                6: [],
            },
            [[0, 1, 2], [3, 4, 5], [6]],
            id="mixed-components",
        ),
        pytest.param(
            {
                10: [20],
                20: [10, 30],
                30: [20],
                -5: [100],
                100: [-5],
                999: [],
            },
            [[10, 20, 30], [-5, 100], [999]],
            id="arbitrary-vertex-identifiers",
        ),
    ],
)
def test_find_components(
    graph: dict[int, list[int]],
    expected: list[list[int]],
) -> None:
    """Проверяет типовые и граничные структуры графа."""
    result = find_components_of_connection(graph)

    assert isinstance(result, list)
    assert all(
        isinstance(component, list) for component in result
    )
    assert normalize(result) == normalize(expected)


def test_graph_is_not_modified() -> None:
    """Проверяет, что поиск не изменяет входной граф."""
    graph = {
        0: [1, 2],
        1: [0],
        2: [0],
        3: [],
    }
    original = deepcopy(graph)

    find_components_of_connection(graph)

    assert graph == original


def test_all_simple_graphs_with_five_vertices() -> None:
    """Сверяет DFS и BFS на всех графах из пяти вершин."""
    vertices = range(5)
    edges = list(combinations(vertices, 2))

    for mask in range(1 << len(edges)):
        graph = _build_graph_from_mask(vertices, edges, mask)
        assert normalize(
            find_components_of_connection(graph)
        ) == normalize(reference_bfs(graph)), (
            f"Failed for edge mask: {mask}"
        )
