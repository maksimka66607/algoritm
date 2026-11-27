"""Задание 6. Представления простого неориентированного графа.

Запуск: python structures/graph.py
Пример выводит четыре представления и сохраняет граф в graph.dot.
Вершины нумеруются с 1; строки и столбцы матриц идут в том же порядке.
Столбцы матрицы инцидентности соответствуют порядку рёбер в списке.
"""

from pathlib import Path


class Graph:
    def __init__(self, vertex_count, edges):
        if vertex_count < 0:
            raise ValueError("Число вершин не может быть отрицательным")

        self.vertices = range(1, vertex_count + 1)
        self._edges = []
        seen = set()

        for first, second in edges:
            if first not in self.vertices or second not in self.vertices:
                raise ValueError("Конец ребра должен быть вершиной графа")
            if first == second:
                raise ValueError("Петли в простом графе запрещены")

            edge = (min(first, second), max(first, second))
            if edge in seen:
                raise ValueError("Повторяющееся ребро")
            seen.add(edge)
            self._edges.append(edge)

    def adjacency_matrix(self):
        """Единица в ячейке означает, что вершины соединены ребром."""
        size = len(self.vertices)
        matrix = [[0] * size for _ in self.vertices]
        for first, second in self._edges:
            matrix[first - 1][second - 1] = 1
            matrix[second - 1][first - 1] = 1
        return matrix

    def incidence_matrix(self):
        """Строки — вершины, столбцы — рёбра."""
        matrix = [[0] * len(self._edges) for _ in self.vertices]
        for column, (first, second) in enumerate(self._edges):
            matrix[first - 1][column] = 1
            matrix[second - 1][column] = 1
        return matrix

    def adjacency_list(self):
        """Для каждой вершины возвращает список её соседей."""
        neighbors = {vertex: [] for vertex in self.vertices}
        for first, second in self._edges:
            neighbors[first].append(second)
            neighbors[second].append(first)
        return neighbors

    def edge_list(self):
        return self._edges.copy()

    def save_dot(self, path):
        """Сохраняет вершины и рёбра в формате Graphviz DOT."""
        lines = ["graph G {"]
        for vertex in self.vertices:
            lines.append(f"    {vertex};")
        for first, second in self._edges:
            lines.append(f"    {first} -- {second};")
        lines.append("}")
        Path(path).write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    graph = Graph(5, [(1, 2), (1, 3), (2, 3), (3, 4)])

    print("Матрица смежности")
    for row in graph.adjacency_matrix():
        print(*row)

    print("\nМатрица инцидентности")
    for row in graph.incidence_matrix():
        print(*row)

    print("\nСписок смежности")
    for vertex, neighbors in graph.adjacency_list().items():
        print(f"{vertex}: {neighbors}")

    print("\nСписок рёбер")
    print(graph.edge_list())

    graph.save_dot("graph.dot")
    print("\nГраф сохранён в graph.dot")


if __name__ == "__main__":
    main()
