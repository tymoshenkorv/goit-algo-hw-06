# Завдання 2

# Напишіть програму, яка використовує алгоритми DFS і BFS для знаходження шляхів у графі, який було розроблено у першому завданні.
# Далі порівняйте результати виконання обох алгоритмів для цього графа, висвітлить різницю в отриманих шляхах. Поясніть, чому шляхи для алгоритмів саме такі.
# Висновки оформлено у вигляді файлу readme.md домашнього завдання.
from collections import deque
from typing import List, Dict, Set, Optional


class Graph:
    def __init__(self):
        self.adjacency_list: Dict[int, List[int]] = {}

    def add_edge(self, u: int, v: int):
        if u not in self.adjacency_list:
            self.adjacency_list[u] = []
        if v not in self.adjacency_list:
            self.adjacency_list[v] = []
        self.adjacency_list[u].append(v)
        self.adjacency_list[v].append(u)  # Assuming undirected graph

    def dfs(self, start: int, goal: int) -> Optional[List[int]]:
        visited: Set[int] = set()
        stack: List[int] = [start]
        parent: Dict[int, Optional[int]] = {start: None}
        visited.add(start)

        while stack:
            node = stack.pop()

            if node == goal:
                return self._reconstruct_path(parent, start, goal)

            for neighbor in self.adjacency_list.get(node, []):
                if neighbor not in visited:
                    visited.add(neighbor)
                    stack.append(neighbor)
                    if neighbor not in parent:
                        parent[neighbor] = node
        return None

    def bfs(self, start: int, goal: int) -> Optional[List[int]]:
        visited: Set[int] = set()
        queue: deque[int] = deque([start])
        parent: Dict[int, Optional[int]] = {start: None}
        visited.add(start)

        while queue:
            node = queue.popleft()

            if node == goal:
                return self._reconstruct_path(parent, start, goal)

            for neighbor in self.adjacency_list.get(node, []):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
                    if neighbor not in parent:
                        parent[neighbor] = node
        return None

    def _reconstruct_path(
        self, parent: Dict[int, Optional[int]], start: int, goal: int
    ) -> List[int]:
        path: List[int] = []
        current = goal
        while current is not None:
            path.append(current)
            current = parent[current]
        path.reverse()
        return path


# Створення графа на основі транспортної мережі з першого завдання
graph = Graph()
edges = [
    (0, 1),
    (0, 2),
    (1, 3),
    (2, 3),
    (3, 4),
    (4, 5),
    (5, 6),
    (6, 7),
    (7, 8),
    (8, 9),
    (0, 9),
    (2, 5),
    (1, 4),
    (3, 7),
]  # Відповідають станціям A-J
for u, v in edges:
    graph.add_edge(u, v)
start_node = 4  # Відповідає станції E
end_node = 8  # Відповідає станції I
# Пошук шляху за допомогою DFS
dfs_path = graph.dfs(start_node, end_node)
print("DFS шлях від E до I:", dfs_path)
# Пошук шляху за допомогою BFS
bfs_path = graph.bfs(start_node, end_node)
print("BFS шлях від E до I:", bfs_path)
# Порівняння результатів
print("\n" + "=" * 60)
print("ПОРІВНЯННЯ АЛГОРИТМІВ DFS ТА BFS")
print("=" * 60)

if dfs_path and bfs_path:
    print(f"\nДовжина DFS шляху: {len(dfs_path)} вершин")
    print(f"Довжина BFS шляху: {len(bfs_path)} вершин")

    if dfs_path == bfs_path:
        print("\nРезультат: DFS і BFS повернули ОДНАКОВИЙ шлях.")
    else:
        print("\nРезультат: DFS і BFS повернули РІЗНІ шляхи.")
        print(f"\nDFS знайшов: {' -> '.join(map(str, dfs_path))}")
        print(f"BFS знайшов: {' -> '.join(map(str, bfs_path))}")
else:
    print("\nПомилка: Один з алгоритмів не знайшов шлях!")
