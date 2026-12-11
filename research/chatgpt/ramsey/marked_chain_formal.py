"""Check a proposed labelled forward chain. No discovery, writers, or target fixtures.

A system is a sequence of first-sign neighbor sets indexed by vertex label;
the second sign is the complement on distinct pairs. This checks witnesses
and induced extension, not maximum order or the existence of a uniform writer.
"""
from itertools import combinations


def verify_chain(stages):
    """Consume ((first_limit, second_limit), rows) stages; return their orders."""
    previous = previous_target = None
    orders = []
    for target, rows in stages:
        a, b = target
        if min(a, b) < 2:
            raise ValueError('invalid clique limit')
        graph = tuple(map(frozenset, rows))
        vertices = set(range(len(graph)))
        for i, neighbors in enumerate(graph):
            if i in neighbors or not neighbors <= vertices or any(i not in graph[j] for j in neighbors):
                raise ValueError('invalid simple undirected graph')
        if previous is not None:
            if (a-previous_target[0], b-previous_target[1]) not in ((0, 1), (1, 0)):
                raise ValueError('expected one unit increment')
            old = set(range(len(previous)))
            if not old < vertices or any(graph[i] & old != previous[i] for i in old):
                raise ValueError('not a labelled induced extension')
        for k, sign in ((a, True), (b, False)):
            for q in combinations(range(len(graph)), k):
                if all((j in graph[i]) == sign for i, j in combinations(q, 2)):
                    raise ValueError(f'forbidden clique at {target}: {q}')
        orders.append(len(graph))
        previous, previous_target = graph, (a, b)
    if not orders:
        raise ValueError('empty chain')
    return tuple(orders)
