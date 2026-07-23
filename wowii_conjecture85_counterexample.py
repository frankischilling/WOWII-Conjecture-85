#!/usr/bin/env python3
"""
Standalone verifier for a counterexample to Written on the Wall II, Conjecture 85.

Graph:
    G = C4[K4], the lexicographic product of a 4-cycle with a 4-clique.

Equivalently, partition the 16 vertices into four 4-cliques A, B, C, D;
join every vertex of A to every vertex of B and D, every vertex of B to
every vertex of C, and every vertex of C to every vertex of D.  There are
no edges between A and C or between B and D.

Conjecture 85 claims:
    tree(G) >= ceil(sqrt(1 + 2 * min_v distEven(v))).
"""

from collections import deque
from itertools import combinations
from math import ceil, sqrt


Q = 4
N = 4 * Q
CLUSTERS = [tuple(range(i * Q, (i + 1) * Q)) for i in range(4)]


def build_graph() -> list[set[int]]:
    adj = [set() for _ in range(N)]

    def add_edge(u: int, v: int) -> None:
        adj[u].add(v)
        adj[v].add(u)

    # Each cluster is a K4.
    for cluster in CLUSTERS:
        for u, v in combinations(cluster, 2):
            add_edge(u, v)

    # Complete joins along the cycle A-B-C-D-A.
    for i in range(4):
        left = CLUSTERS[i]
        right = CLUSTERS[(i + 1) % 4]
        for u in left:
            for v in right:
                add_edge(u, v)

    return adj


def distances_from(adj: list[set[int]], source: int) -> list[int]:
    dist = [-1] * len(adj)
    dist[source] = 0
    queue = deque([source])
    while queue:
        u = queue.popleft()
        for v in adj[u]:
            if dist[v] == -1:
                dist[v] = dist[u] + 1
                queue.append(v)
    return dist


def dist_even_values(adj: list[set[int]]) -> list[int]:
    return [
        sum(d % 2 == 0 for d in distances_from(adj, source))
        for source in range(len(adj))
    ]


def induced_edge_count(adj: list[set[int]], mask: int) -> int:
    twice_edges = 0
    for u in range(len(adj)):
        if mask & (1 << u):
            twice_edges += sum(bool(mask & (1 << v)) for v in adj[u])
    return twice_edges // 2


def induced_is_connected(adj: list[set[int]], mask: int) -> bool:
    if mask == 0:
        return False

    first_bit = mask & -mask
    first = first_bit.bit_length() - 1
    seen = 1 << first
    stack = [first]

    while stack:
        u = stack.pop()
        for v in adj[u]:
            bit = 1 << v
            if mask & bit and not seen & bit:
                seen |= bit
                stack.append(v)

    return seen == mask


def induced_is_tree(adj: list[set[int]], mask: int) -> bool:
    order = mask.bit_count()
    return (
        induced_is_connected(adj, mask)
        and induced_edge_count(adj, mask) == order - 1
    )


def largest_induced_tree(adj: list[set[int]]) -> tuple[int, tuple[int, ...]]:
    n = len(adj)
    for order in range(n, 0, -1):
        for vertices in combinations(range(n), order):
            mask = sum(1 << v for v in vertices)
            if induced_is_tree(adj, mask):
                return order, vertices
    raise AssertionError("A nonempty graph always has a one-vertex induced tree.")


def main() -> None:
    adj = build_graph()
    edge_count = sum(len(neighbors) for neighbors in adj) // 2
    even_counts = dist_even_values(adj)
    tree_size, witness = largest_induced_tree(adj)
    conjectured_bound = ceil(sqrt(1 + 2 * min(even_counts)))

    print(f"vertices: {N}")
    print(f"edges: {edge_count}")
    print(f"clusters: {CLUSTERS}")
    print(f"distEven values: {even_counts}")
    print(f"minimum distEven: {min(even_counts)}")
    print(f"largest induced tree size: {tree_size}")
    print(f"induced-tree witness: {witness}")
    print(f"Conjecture 85 lower bound: {conjectured_bound}")
    print(f"counterexample verified: {tree_size < conjectured_bound}")

    assert edge_count == 88
    assert even_counts == [5] * 16
    assert tree_size == 3
    assert conjectured_bound == 4
    assert tree_size < conjectured_bound


if __name__ == "__main__":
    main()
