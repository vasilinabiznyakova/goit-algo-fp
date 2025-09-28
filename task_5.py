import uuid
from collections import deque
from typing import Dict, Tuple, List

import networkx as nx
import matplotlib.pyplot as plt


class Node:
    def __init__(self, key, color="#4a6fa5"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color    # поточний колір відображення в HEX
        self.id = str(uuid.uuid4())  # унікальний id для графа


def add_edges(graph: nx.DiGraph, node: Node, pos: Dict[str, Tuple[float, float]], x=0.0, y=0.0, layer=1) -> None:
    """Рекурсивно (тільки для побудови позицій та ребер!) додаємо вузли/ребра у граф NetworkX."""
    if node is None:
        return
    graph.add_node(node.id, color=node.color, label=node.val)
    if node.left:
        graph.add_edge(node.id, node.left.id)
        lx = x - 1 / (2 ** layer)
        pos[node.left.id] = (lx, y - 1)
        add_edges(graph, node.left, pos, x=lx, y=y - 1, layer=layer + 1)
    if node.right:
        graph.add_edge(node.id, node.right.id)
        rx = x + 1 / (2 ** layer)
        pos[node.right.id] = (rx, y - 1)
        add_edges(graph, node.right, pos, x=rx, y=y - 1, layer=layer + 1)


def build_graph_and_positions(root: Node) -> Tuple[nx.DiGraph, Dict[str, Tuple[float, float]]]:
    """Готуємо граф і фіксовані позиції для всіх вузлів (малюємо як дерево)."""
    G = nx.DiGraph()
    pos = {root.id: (0.0, 0.0)}
    add_edges(G, root, pos)
    return G, pos


# ---------- Утиліти для кольорів та кадрів ----------
def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


def hex_color(rgb: Tuple[int, int, int]) -> str:
    return "#{:02X}{:02X}{:02X}".format(*rgb)


def gradient_color(idx: int, total: int,
                   start_rgb: Tuple[int, int, int] = (18, 30, 60),    # темний синій #121E3C
                   end_rgb:   Tuple[int, int, int] = (178, 215, 255)  # світлий блакитний #B2D7FF
                   ) -> str:
    """ інтерполюємо колір у #RRGGBB від темного до світлого за порядком відвідування."""
    if total <= 1:
        t = 1.0
    else:
        t = idx / (total - 1)
    r = int(round(lerp(start_rgb[0], end_rgb[0], t)))
    g = int(round(lerp(start_rgb[1], end_rgb[1], t)))
    b = int(round(lerp(start_rgb[2], end_rgb[2], t)))
    return hex_color((r, g, b))


def draw_frame(G: nx.DiGraph, pos: Dict[str, Tuple[float, float]], title: str = "", pause: float = 0.6) -> None:
    """Малюємо один крок обходу: кольори беремо з атрибутів вузлів графа."""
    colors = [data["color"] for _, data in G.nodes(data=True)]
    labels = {nid: data["label"] for nid, data in G.nodes(data=True)}
    plt.clf()
    plt.title(title)
    nx.draw(G, pos=pos, labels=labels, arrows=False, node_size=2200, node_color=colors)
    plt.pause(pause)


# ---------- ІТЕРАТИВНІ ОБХОДИ: DFS (стек) та BFS (черга) ----------
def iterative_dfs(root: Node) -> List[Node]:
    """Ітеративний DFS (стек). Повертає порядок відвідування вузлів."""
    order: List[Node] = []
    stack: List[Node] = [root]
    visited = set()
    while stack:
        node = stack.pop()
        if node is None or node.id in visited:
            continue
        visited.add(node.id)
        order.append(node)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return order


def iterative_bfs(root: Node) -> List[Node]:
    """Ітеративний BFS (черга). Повертає порядок відвідування вузлів."""
    order: List[Node] = []
    q: deque[Node] = deque([root])
    visited = set([root.id])
    while q:
        node = q.popleft()
        order.append(node)
        for child in (node.left, node.right):
            if child and child.id not in visited:
                visited.add(child.id)
                q.append(child)
    return order


def visualize_traversal(root: Node, mode: str = "DFS", pause: float = 0.6) -> None:
    """
    Візуалізує обхід «крок за кроком», підсвічуючи відвідані вузли градієнтом від темного до світлого.
    mode: "DFS" або "BFS". Без рекурсії — тільки стек/черга.
    """
    G, pos = build_graph_and_positions(root)

    # початковий кадр
    for nid in G.nodes:
        G.nodes[nid]["color"] = "#cfd8e3" 
    plt.figure(figsize=(9, 6))
    plt.ion()
    draw_frame(G, pos, title=f"Початкове дерево ({mode})", pause=0.8)

    # визначаємо порядок обходу
    order = iterative_dfs(root) if mode.upper() == "DFS" else iterative_bfs(root)
    total = len(order)

    # фарбуємо по мірі відвідування
    for i, node in enumerate(order):
        color = gradient_color(i, total)
        G.nodes[node.id]["color"] = color
        draw_frame(G, pos, title=f"{mode}: крок {i+1}/{total} — відвідано вузол {node.val}", pause=pause)

    # фінальний кадр на екрані
    plt.ioff()
    draw_frame(G, pos, title=f"{mode}: завершено", pause=0.001)
    plt.show()


# ---------- Приклад побудови дерева та запуск візуалізацій ----------
if __name__ == "__main__":
    # Будуємо невелике бінарне дерево (можеш замінити на своє або на дерево з купи завдання 4)
    root = Node(8)
    root.left = Node(4)
    root.right = Node(12)
    root.left.left = Node(2)
    root.left.right = Node(6)
    root.right.left = Node(10)
    root.right.right = Node(14)
    root.right.right.left = Node(13)

    # Візуалізація DFS (стек) — темний -> світлий за порядком відвідування
    visualize_traversal(root, mode="DFS", pause=0.6)

    # Візуалізація BFS (черга)
    visualize_traversal(root, mode="BFS", pause=0.6)
