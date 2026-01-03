# Завдання 1

# Створіть граф за допомогою бібліотеки networkX для моделювання певної реальної мережі (наприклад, транспортної мережі міста, соціальної мережі, інтернет-топології).

# info
# 📖 Реальну мережу можна вибрати на свій розсуд, якщо немає можливості придумати свою мережу, наближену до реальності.

# Візуалізуйте створений граф, проведіть аналіз основних характеристик (наприклад, кількість вершин та ребер, ступінь вершин).
import networkx as nx
import matplotlib.pyplot as plt
import random
# Створення графа для моделювання транспортної мережі міста
G = nx.Graph()
# Додавання вершин (станцій)
stations = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J']
G.add_nodes_from(stations)
# Додавання ребер (маршрутів між станціями)
routes = [
    ('A', 'B'), ('A', 'C'), ('B', 'D'), ('C', 'D'),
    ('D', 'E'), ('E', 'F'), ('F', 'G'), ('G', 'H'),
    ('H', 'I'), ('I', 'J'), ('A', 'J'), ('C', 'F'),
    ('B', 'E'), ('D', 'H')
]
G.add_edges_from(routes)
# Візуалізація графа
pos = nx.spring_layout(G)
nx.draw(G, pos, with_labels=True, node_color='lightblue', edge_color='gray', node_size=2000, font_size=16)
plt.title("Транспортна мережа міста")
plt.show()
# Аналіз основних характеристик графа
print("Кількість вершин:", G.number_of_nodes())
print("Кількість ребер:", G.number_of_edges())
print("Ступінь вершин:")
for node, degree in G.degree():
    print(f"Вершина {node}: {degree}")
# Додатковий аналіз: пошук найкоротшого шляху між двома станціями
start_station = 'E'
end_station = 'I'
shortest_path = nx.shortest_path(G, source=start_station, target=end_station)
print(f"Найкоротший шлях від {start_station} до {end_station}:", shortest_path)