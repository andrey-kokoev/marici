"""Predict rooted finish weights from unweighted quotients (NetworkX graph atlas).
Run: uv run --no-project --with networkx python research/grothendieck/ramsey_twin_quotient_cell.py
"""
from collections import Counter
from itertools import combinations
from math import factorial, prod

import networkx as nx


def compositions(n, k):
    for cuts in combinations(range(1, n), k - 1):
        ends = (0, *cuts, n)
        yield tuple(y-x for x, y in zip(ends, ends[1:]))


def weights(q, n, d, a):
    vertices = range(len(q))
    neighbors = [frozenset(q[i]) for i in vertices]
    if len(set(neighbors)) < len(q) or any(neighbors[i] & neighbors[j] for i,j in q.edges):
        return Counter()
    independent = [()]
    for i in vertices:
        independent += [s+(i,) for s in independent if neighbors[i].isdisjoint(s)]
    if max(map(len, independent)) > a:
        return Counter()
    group = list(nx.isomorphism.GraphMatcher(q, q).isomorphisms_iter())
    counts = Counter()
    for w in compositions(n, len(q)):
        images = [tuple(w[p[i]] for i in vertices) for p in group]
        if w != min(images) or max(sum(w[i] for i in s) for s in independent) != a:
            continue
        stabilizer = [p for p, image in zip(group, images) if image == w]
        for root in vertices:
            if root != min(p[root] for p in stabilizer) or sum(w[i] for i in neighbors[root]) != d:
                continue
            internal = prod(factorial(size-int(i==root)) for i,size in enumerate(w))
            counts[internal*sum(p[root]==root for p in stabilizer)] += 1
    return counts


if __name__ == '__main__':
    atlas = nx.graph_atlas_g()
    for n,d,expected in [(6,2,{2:2}), (6,3,{2:1}), (7,2,{8:1}), (7,3,{2:1,4:1})]:
        assert weights(nx.cycle_graph(5), n, d, 3) == expected
    total = Counter()
    for index,q in enumerate(atlas):
        if not len(q):
            continue
        result = weights(q, 7, 2, 3)
        if result:
            print(index, len(q), sorted(q.edges), dict(sorted(result.items())))
            total.update(result)
    assert total == {1:7, 2:6, 4:3, 8:1}
    assert sum(m*(48//s) for s,m in total.items()) == 522
