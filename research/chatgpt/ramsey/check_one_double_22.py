"""Small counterexample to 18 independent classes plus one double class.
Run with uv run --with python-sat python check_one_double_22.py.
"""
from itertools import combinations, combinations_with_replacement, product
from check_continuation import append, groups, rows
from search_slot_bound import Parent, host_graph


def coexist(p, values):
    # Test every coloring of the mutual edges. Only old cliques of order
    # 5-k can complete a monochromatic k-subset of these new occurrences.
    pairs = list(combinations(range(len(values)), 2))
    for colors in product((0, 1), repeat=len(pairs)):
        edges = dict(zip(pairs, colors))
        if any(any((values[i] & values[j] if c else ~(values[i] | values[j])) & t == t
                   for t in p.triangles[c]) for (i, j), c in edges.items()):
            continue
        g = p.g
        for i, x in enumerate(values):
            g = append(g, x | sum(1 << (p.n+j) for j in range(i) if edges[j, i]))
        if not list(groups(g, 5)):
            return True
    return False


def audit():
    p = Parent(host_graph(0), 22)
    anchors = dict(zip(p.omitted, p.anchors))
    repeats = (2349434, 2611578, 3928221)
    z, x, y = 2159092, 2136632, 623352
    legal = set(rows(p.g))
    assert len(legal) == 41982 and set((*repeats, z, x, y)) <= legal
    assert all(coexist(p, (r, r)) for r in repeats)
    # Every repeatable row must belong to the double class. The host
    # saturates all classes, so exactly two anchors must also belong to it.
    possible = []
    for a, b in combinations(anchors, 2):
        values = (*repeats, anchors[a], anchors[b])
        if not any(coexist(p, q) for q in combinations_with_replacement(values, 3)):
            possible.append((a, b))
    print('surviving anchor pairs:', possible)
    assert possible == [(34, 37)]
    for v, expected in ((z, [37]), (x, [36]), (y, [36])):
        blocked = [i for i, r in anchors.items() if not coexist(p, (v, r))]
        print(v, 'incompatible with', blocked)
        assert blocked == expected
    # z cannot share any of the 18 independent classes. Once it joins
    # anchor 34, neither x nor y can join the double class.
    assert all(coexist(p, (anchors[34], z, v)) for v in (x, y))
    assert coexist(p, (x, y))
    print('Both rows require the independent class of site 36 but can coexist.')


if __name__ == '__main__':
    audit()
