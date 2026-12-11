"""Stage-independent extension relation. The directed mark is carried unchanged.
Input contract: a finite simple first-sign graph already within the bounds.
The second sign is the complement on distinct vertices. Nodes are opaque IDs.
"""
from itertools import combinations


def next_states(graph, mark, fresh, bounds):
    """Yield every legal one-point extension. Enumeration order has no meaning."""
    if fresh in graph or any(v not in graph for v in mark):
        raise ValueError('expected a fresh identity and a live mark')
    if min(bounds) < 2:
        raise ValueError('clique sizes must be at least two')
    vertices = frozenset(graph)
    def cliques(size, sign):
        return [frozenset(q) for q in combinations(vertices, size)
                if all((b in graph[a]) == sign for a,b in combinations(q, 2))]
    forbidden_contacts = cliques(bounds[0]-1, True)
    required_contacts = cliques(bounds[1]-1, False)
    for size in range(len(vertices)+1):
        for choice in combinations(vertices, size):
            row = frozenset(choice)
            if any(q <= row for q in forbidden_contacts) or any(q.isdisjoint(row) for q in required_contacts):
                continue
            out = {v: frozenset(ns) | ({fresh} if v in row else set()) for v,ns in graph.items()}
            out[fresh] = row
            yield out, mark


def unique_next_state(graph, mark, fresh, bounds):
    """Never turn enumeration order into a move-selection rule."""
    states = next_states(graph, mark, fresh, bounds)
    first = next(states, None)
    if first is None:
        raise ValueError('no legal move')
    if next(states, None) is not None:
        raise ValueError('no unique move under the supplied bounds')
    return first
