"""Color the row compatibility graph by lazy SAT separation.
Run with uv run --with python-sat python check_slot_coloring.py [order].
"""
from sys import argv
from pysat.solvers import Solver
from search_slot_bound import Parent, host_graph, COLORS, bits
from check_continuation import rows


def adjacency(p, xs):
    all_rows = (1 << len(xs)) - 1
    cols = [sum(1 << i for i, x in enumerate(xs) if x >> j & 1) for j in range(p.n)]
    graph = [0] * len(xs)
    for c in COLORS:
        col = [s if c else all_rows ^ s for s in cols]
        support = []
        for t in p.triangles[c]:
            i, j, k = bits(t)
            s = col[i] & col[j] & col[k]
            if s:
                support.append((t, s))
        for i, x in enumerate(xs):
            z = x if c else ~x
            possible = all_rows
            for t, s in support:
                if z & t == t:
                    possible &= ~s
            graph[i] |= possible
    return graph


def color(graph, anchors, limit):
    # Reserve one label for each of the already compatible host rows.
    # A clause requires at least one label. Single-valuedness is optional:
    # a cover by independent sets is equivalent to a proper coloring.
    m = len(graph)
    assert len(set(anchors)) == len(anchors)
    assert all(not (a >> i & 1) for i, a in enumerate(graph)), 'a repeated row is legal'
    with Solver(name='cadical195') as s:
        for k, j in enumerate(anchors):
            s.add_clause([1 + k*m + j])
        for i, adj in enumerate(graph):
            s.add_clause([1 + k*m + i for k, j in enumerate(anchors) if not adj >> j & 1])
        for it in range(limit):
            if not s.solve():
                return 'impossible', it, None
            classes = [0] * len(anchors)
            assigned = 0
            for v in s.get_model():
                if v > 0:
                    k, i = divmod(v-1, m)
                    if assigned >> i & 1 or graph[i] >> anchors[k] & 1:
                        continue
                    classes[k] |= 1 << i
                    assigned |= 1 << i
            assert assigned.bit_count() == m
            conflicts = 0
            for k, mask in enumerate(classes):
                for i in bits(mask):
                    bad = graph[i] & mask & ((1 << (i+1))-1)
                    if bad:
                        conflicts += 1
                        for _ in range(min(3, bad.bit_count())):
                            j = (bad & -bad).bit_length()-1
                            s.add_clause([-(k*m+i+1), -(k*m+j+1)])
                            bad &= bad-1
            if not conflicts:
                assert sum(classes) == (1 << m)-1
                for k, mask in enumerate(classes):
                    assert mask >> anchors[k] & 1
                    assert all(not (graph[i] & mask) for i in bits(mask))
                return 'cover', it, classes
    return 'unknown', limit, None


if __name__ == '__main__':
    p = Parent(host_graph(0), int(argv[1]) if len(argv)>1 else 28)
    xs = rows(p.g)
    g = adjacency(p, xs)
    outcome, rounds, classes = color(g, [xs.index(x) for x in p.anchors], 600)
    print(len(xs), outcome, rounds, [s.bit_count() for s in classes] if classes else '')
