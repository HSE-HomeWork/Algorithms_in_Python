"""Поиск компонентов связности графа."""


def dfs(
    graph: dict[int, list[int]],
    curr: int,
    visited: set[int],
    component: list[int],
) -> None:
    """Обход графа в глубину."""
    visited.add(curr)
    for neighbor in graph[curr]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited, component)
    component.append(curr)


def find_components_of_connection(
    list_of_adjacency: dict[int, list[int]],
) -> list[list[int]]:
    """Поиск компонентов связности."""
    answer = []
    visited: set[int] = set()
    for key in list_of_adjacency:
        if key not in visited:
            pre_answer: list[int] = []
            dfs(list_of_adjacency, key, visited, pre_answer)
            answer.append(pre_answer)
    return answer
