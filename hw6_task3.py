# Завдання 3
# Реалізуйте алгоритм Дейкстри для знаходження найкоротшого шляху в розробленому графі:
# додайте у граф ваги до ребер та знайдіть найкоротший шлях між всіма вершинами графа.

import networkx as nx
import matplotlib.pyplot as plt
import heapq
from typing import Dict, List, Tuple, Optional


def dijkstra(
    graph: nx.Graph, start: str
) -> Tuple[Dict[str, float], Dict[str, Optional[str]]]:
    """
    Реалізація алгоритму Дейкстри для пошуку найкоротших шляхів.

    Args:
        graph: Граф NetworkX з вагами
        start: Початкова вершина

    Returns:
        distances: Словник з найкоротшими відстанями від початкової вершини
        previous: Словник з попередніми вершинами для відновлення шляху
    """
    # Ініціалізація відстаней (спочатку всі нескінченні)
    distances = {node: float("infinity") for node in graph.nodes()}
    distances[start] = 0

    # Словник для відновлення шляху
    previous = {node: None for node in graph.nodes()}

    # Пріоритетна черга: (відстань, вершина)
    priority_queue = [(0, start)]

    # Множина відвіданих вершин
    visited = set()

    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)

        # Якщо вершина вже відвідана, пропускаємо
        if current_node in visited:
            continue

        visited.add(current_node)

        # Перевіряємо всіх сусідів
        for neighbor in graph.neighbors(current_node):
            if neighbor in visited:
                continue

            # Отримуємо вагу ребра
            weight = graph[current_node][neighbor]["weight"]
            distance = current_distance + weight

            # Якщо знайдено коротший шлях, оновлюємо
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_node
                heapq.heappush(priority_queue, (distance, neighbor))

    return distances, previous


def reconstruct_path(
    previous: Dict[str, Optional[str]], start: str, end: str
) -> List[str]:
    """
    Відновлення шляху від початкової до кінцевої вершини.

    Args:
        previous: Словник попередніх вершин
        start: Початкова вершина
        end: Кінцева вершина

    Returns:
        Список вершин, що утворюють шлях
    """
    path = []
    current = end

    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()

    # Якщо шлях не починається з початкової вершини, значить шляху не існує
    if path[0] != start:
        return []

    return path


def visualize_graph_with_weights(graph: nx.Graph, title: str = "Граф з вагами"):
    """Візуалізація графа з вагами ребер."""
    pos = nx.spring_layout(graph, seed=42)

    plt.figure(figsize=(12, 8))

    # Малюємо вершини та ребра
    nx.draw(
        graph,
        pos,
        with_labels=True,
        node_color="lightblue",
        edge_color="gray",
        node_size=2000,
        font_size=16,
        font_weight="bold",
    )

    # Додаємо ваги ребер
    edge_labels = nx.get_edge_attributes(graph, "weight")
    nx.draw_networkx_edge_labels(
        graph, pos, edge_labels=edge_labels, font_size=12, font_color="red"
    )

    plt.title(title)
    plt.axis("off")
    plt.tight_layout()
    plt.show()


def visualize_shortest_path(
    graph: nx.Graph, path: List[str], start: str, end: str, distance: float
):
    """Візуалізація найкоротшого шляху."""
    pos = nx.spring_layout(graph, seed=42)

    plt.figure(figsize=(12, 8))

    # Малюємо всі вершини
    nx.draw_networkx_nodes(graph, pos, node_color="lightgray", node_size=2000)

    # Підсвічуємо вершини шляху
    nx.draw_networkx_nodes(
        graph, pos, nodelist=path, node_color="lightgreen", node_size=2000
    )

    # Підсвічуємо початкову та кінцеву вершини
    nx.draw_networkx_nodes(
        graph, pos, nodelist=[start], node_color="yellow", node_size=2000
    )
    nx.draw_networkx_nodes(
        graph, pos, nodelist=[end], node_color="orange", node_size=2000
    )

    # Малюємо всі ребра
    nx.draw_networkx_edges(graph, pos, edge_color="lightgray", width=1)

    # Підсвічуємо ребра шляху
    path_edges = [(path[i], path[i + 1]) for i in range(len(path) - 1)]
    nx.draw_networkx_edges(graph, pos, edgelist=path_edges, edge_color="green", width=3)

    # Додаємо підписи вершин
    nx.draw_networkx_labels(graph, pos, font_size=16, font_weight="bold")

    # Додаємо ваги ребер
    edge_labels = nx.get_edge_attributes(graph, "weight")
    nx.draw_networkx_edge_labels(
        graph, pos, edge_labels=edge_labels, font_size=12, font_color="red"
    )

    plt.title(
        f"Найкоротший шлях від {start} до {end}\n"
        f"Довжина: {distance:.1f}\n"
        f"Шлях: {' → '.join(path)}"
    )
    plt.axis("off")
    plt.tight_layout()
    plt.show()


def main():
    """Головна функція програми."""
    # Створення графа для моделювання транспортної мережі міста
    G = nx.Graph()

    # Додавання вершин (станцій)
    stations = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]
    G.add_nodes_from(stations)

    # Додавання ребер з вагами (відстані між станціями)
    # Ваги представляють відстань у кілометрах або час у хвилинах
    weighted_routes = [
        ("A", "B", 4),
        ("A", "C", 2),
        ("B", "D", 5),
        ("C", "D", 8),
        ("D", "E", 3),
        ("E", "F", 2),
        ("F", "G", 6),
        ("G", "H", 3),
        ("H", "I", 4),
        ("I", "J", 5),
        ("A", "J", 10),
        ("C", "F", 7),
        ("B", "E", 6),
        ("D", "H", 9),
    ]

    for u, v, weight in weighted_routes:
        G.add_edge(u, v, weight=weight)

    print("=" * 70)
    print("АНАЛІЗ ТРАНСПОРТНОЇ МЕРЕЖІ МІСТА З АЛГОРИТМОМ ДЕЙКСТРИ")
    print("=" * 70)

    # Візуалізація графа з вагами
    print("\n[1] Візуалізація графа з вагами...")
    visualize_graph_with_weights(G, "Транспортна мережа міста з вагами")

    # Базова інформація про граф
    print(f"\nКількість станцій: {G.number_of_nodes()}")
    print(f"Кількість маршрутів: {G.number_of_edges()}")

    print("\nСтупінь вершин (кількість з'єднань):")
    for node, degree in G.degree():
        print(f"  Станція {node}: {degree} з'єднань")

    # Знаходження найкоротших шляхів від кожної вершини до всіх інших
    print("\n" + "=" * 70)
    print("НАЙКОРОТШІ ШЛЯХИ МІЖ УСІМА ПАРАМИ СТАНЦІЙ")
    print("=" * 70)

    # Матриця найкоротших відстаней
    all_pairs_distances = {}
    all_pairs_paths = {}

    for start_station in stations:
        distances, previous = dijkstra(G, start_station)
        all_pairs_distances[start_station] = distances
        all_pairs_paths[start_station] = previous

        print(f"\n📍 Від станції {start_station}:")
        print("-" * 50)

        for end_station in stations:
            if start_station != end_station:
                path = reconstruct_path(previous, start_station, end_station)
                distance = distances[end_station]

                if path:
                    print(
                        f"  → {end_station}: {distance:.1f} (шлях: {' → '.join(path)})"
                    )
                else:
                    print(f"  → {end_station}: шлях не знайдено")

    # Приклади візуалізації найкоротших шляхів
    print("\n" + "=" * 70)
    print("ВІЗУАЛІЗАЦІЯ НАЙКОРОТШИХ ШЛЯХІВ")
    print("=" * 70)

    # Приклад 1: Шлях від A до I
    start = "A"
    end = "I"
    distances, previous = dijkstra(G, start)
    path = reconstruct_path(previous, start, end)

    print(f"\n[2] Найкоротший шлях від {start} до {end}:")
    print(f"    Шлях: {' → '.join(path)}")
    print(f"    Відстань: {distances[end]:.1f}")
    visualize_shortest_path(G, path, start, end, distances[end])

    # Приклад 2: Шлях від E до J
    start = "E"
    end = "J"
    distances, previous = dijkstra(G, start)
    path = reconstruct_path(previous, start, end)

    print(f"\n[3] Найкоротший шлях від {start} до {end}:")
    print(f"    Шлях: {' → '.join(path)}")
    print(f"    Відстань: {distances[end]:.1f}")
    visualize_shortest_path(G, path, start, end, distances[end])

    # Приклад 3: Шлях від C до H
    start = "C"
    end = "H"
    distances, previous = dijkstra(G, start)
    path = reconstruct_path(previous, start, end)

    print(f"\n[4] Найкоротший шлях від {start} до {end}:")
    print(f"    Шлях: {' → '.join(path)}")
    print(f"    Відстань: {distances[end]:.1f}")
    visualize_shortest_path(G, path, start, end, distances[end])

    # Аналіз найдовших та найкоротших шляхів
    print("\n" + "=" * 70)
    print("СТАТИСТИКА НАЙКОРОТШИХ ШЛЯХІВ")
    print("=" * 70)

    # Збір всіх відстаней
    all_distances = []
    for start in stations:
        for end in stations:
            if start != end:
                dist = all_pairs_distances[start][end]
                if dist != float("infinity"):
                    all_distances.append((start, end, dist))

    # Сортування
    all_distances.sort(key=lambda x: x[2])

    print("\n🏆 ТОП-5 найкоротших маршрутів:")
    for i, (start, end, dist) in enumerate(all_distances[:5], 1):
        path = reconstruct_path(all_pairs_paths[start], start, end)
        print(f"{i}. {start} → {end}: {dist:.1f} ({' → '.join(path)})")

    print("\n⚠️ ТОП-5 найдовших маршрутів:")
    for i, (start, end, dist) in enumerate(all_distances[-5:][::-1], 1):
        path = reconstruct_path(all_pairs_paths[start], start, end)
        print(f"{i}. {start} → {end}: {dist:.1f} ({' → '.join(path)})")

    # Середня відстань
    avg_distance = sum(d[2] for d in all_distances) / len(all_distances)
    print(f"\n📊 Середня відстань між станціями: {avg_distance:.2f}")

    print("\n" + "=" * 70)
    print("ЗАВЕРШЕНО")
    print("=" * 70)


if __name__ == "__main__":
    main()
