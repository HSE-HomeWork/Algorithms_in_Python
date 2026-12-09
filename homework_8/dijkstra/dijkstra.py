"""Реализация алгоритма Дейкстры."""

from collections.abc import Hashable
from math import inf


def _relax_neighbors[Vertex: Hashable](
    row: list[int | None],
    vertices: list[Vertex],
    distance: float,
    answer: dict[Vertex, int | float],
    visited: set[Vertex],
) -> None:
    """Обновляет расстояния до соседних вершин."""
    for index, weight in enumerate(row):
        neighbor = vertices[index]

        if weight is None or neighbor in visited:
            continue

        new_distance = distance + weight
        answer[neighbor] = min(answer[neighbor], new_distance)


def dikstra[Vertex: Hashable](
    start: Vertex,
    graph: dict[Vertex, list[int | None]],
) -> dict[Vertex, int | float]:
    """Находит кратчайшие расстояния от заданной вершины."""
    vertices = list(graph)
    if start not in graph:
        raise KeyError(start)

    answer: dict[Vertex, int | float] = dict.fromkeys(
        vertices, inf
    )
    answer[start] = 0
    visited: set[Vertex] = set()

    while len(visited) < len(vertices):
        cur_vertex = min(
            (
                vertex
                for vertex in vertices
                if vertex not in visited
            ),
            key=answer.__getitem__,
        )

        if answer[cur_vertex] == inf:
            break

        visited.add(cur_vertex)
        _relax_neighbors(
            graph[cur_vertex],
            vertices,
            answer[cur_vertex],
            answer,
            visited,
        )

    return answer
