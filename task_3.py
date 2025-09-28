import heapq
from typing import Dict, List, Tuple

Weight = float
Node = str
Adj = Dict[Node, List[Tuple[Node, Weight]]]


class Graph:
    def __init__(self):
        self.adj: Adj = {}

    def add_edge(self, u: Node, v: Node, w: Weight) -> None:
        if w < 0:
            raise ValueError("Дейкстрі не підтримує від'ємні ваги ребер")
        self.adj.setdefault(u, []).append((v, w))

    def nodes(self) -> List[Node]:
        s = set(self.adj.keys())
        for u in self.adj:
            for v, _ in self.adj[u]:
                s.add(v)
        return list(s)


def dijkstra(g: Graph, source: Node) -> Dict[Node, Weight]:
    INF = float("inf")
    dist: Dict[Node, Weight] = {v: INF for v in g.nodes()}
    if source not in dist:
        dist[source] = 0.0
    dist[source] = 0.0

    pq: List[Tuple[Weight, Node]] = [(0.0, source)] 
    while pq:
        d, u = heapq.heappop(pq)
        if d != dist[u]:
            continue 
        for v, w in g.adj.get(u, []):
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    return dist


if __name__ == "__main__":
    # Мінімальний приклад: НЕорієнтований граф (ребра в обидва боки)
    g = Graph()
    edges = [
        ("A", "B", 4),
        ("B", "A", 4),
        ("A", "C", 2),
        ("C", "A", 2),
        ("C", "B", 1),
        ("B", "C", 1),
        ("B", "D", 5),
        ("D", "B", 5),
        ("D", "E", 2),
        ("E", "D", 2),
        ("C", "E", 10),
        ("E", "C", 10),
    ]
    for u, v, w in edges:
        g.add_edge(u, v, w)

    dist = dijkstra(g, "A")


    assert abs(dist["A"] - 0) < 1e-9
    assert abs(dist["C"] - 2) < 1e-9  # A->C = 2
    assert abs(dist["B"] - 3) < 1e-9  # A->C->B = 2+1
    assert abs(dist["D"] - 8) < 1e-9  # A->C->B->D = 2+1+5
    assert abs(dist["E"] - 10) < 1e-9  # A->C->B->D->E = 10

    print("✅ Дейкстрі з бінарною купою: виконано та перевірено.")
