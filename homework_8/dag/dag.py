"""Проверка графа на циклы и топологическая сортировка."""

from collections import deque
from collections.abc import Hashable

WHITE = 0
GRAY = 1
BLACK = 2


def _get_vertices[Vertex: Hashable](
    graph: dict[Vertex, list[Vertex]],
) -> list[Vertex]:
    """Собирает все вершины графа."""
    vertices = list(graph)
    known = set(vertices)

    for neighbors in graph.values():
        for neighbor in neighbors:
            if neighbor not in known:
                known.add(neighbor)
                vertices.append(neighbor)

    return vertices


def _build_indegrees[Vertex: Hashable](
    graph: dict[Vertex, list[Vertex]],
    vertices: list[Vertex],
) -> dict[Vertex, int]:
    """Вычисляет входящие степени всех вершин."""
    indegree = dict.fromkeys(vertices, 0)

    for neighbors in graph.values():
        for neighbor in neighbors:
            indegree[neighbor] += 1

    return indegree


def _run_kahn[Vertex: Hashable](
    graph: dict[Vertex, list[Vertex]],
    vertices: list[Vertex],
    indegree: dict[Vertex, int],
) -> list[Vertex]:
    """Строит топологический порядок алгоритмом Кана."""
    queue = deque(
        vertex for vertex in vertices if indegree[vertex] == 0
    )
    order = []

    while queue:
        current = queue.popleft()
        order.append(current)

        for neighbor in graph.get(current, []):
            indegree[neighbor] -= 1

            if indegree[neighbor] == 0:
                queue.append(neighbor)

    return order


def topological_sort[Vertex: Hashable](
    graph: dict[Vertex, list[Vertex]],
) -> list[Vertex] | None:
    """Возвращает топологический порядок или None при цикле."""
    vertices = _get_vertices(graph)
    indegree = _build_indegrees(graph, vertices)
    order = _run_kahn(graph, vertices, indegree)

    if len(order) != len(vertices):
        return None

    return order


def dfs[Vertex: Hashable](
    current: Vertex,
    graph: dict[Vertex, list[Vertex]],
    colors: dict[Vertex, int],
    path: list[Vertex],
) -> list[Vertex] | None:
    """Ищет цикл при помощи трёхцветного DFS."""
    colors[current] = GRAY
    path.append(current)

    for neighbor in graph.get(current, []):
        if colors[neighbor] == WHITE:
            cycle = dfs(neighbor, graph, colors, path)

            if cycle is not None:
                return cycle

        elif colors[neighbor] == GRAY:
            cycle_start = path.index(neighbor)
            return [*path[cycle_start:], neighbor]

    path.pop()
    colors[current] = BLACK
    return None


def find_cycle[Vertex: Hashable](
    graph: dict[Vertex, list[Vertex]],
) -> list[Vertex] | None:
    """Находит один цикл в ориентированном графе."""
    vertices = _get_vertices(graph)
    colors = dict.fromkeys(vertices, WHITE)
    path: list[Vertex] = []

    for vertex in vertices:
        if colors[vertex] == WHITE:
            cycle = dfs(vertex, graph, colors, path)

            if cycle is not None:
                return cycle

    return None
