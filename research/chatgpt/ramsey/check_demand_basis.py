"""Check graded maximal masks independently of [3,4] signature construction."""
from itertools import combinations, combinations_with_replacement, product

from check_construction_memory import add, masks, signature


ORDER = (4, 3)  # N, Y


def boundary(n, g, c, size):
    return [sites for sites, edges in masks(n, size)
            if (g & edges) == (edges if c else 0)]


def band(n, g, c, t):
    # Each row is a bitmask of contacts OPPOSITE to the block color.
    avoid = boundary(n, g, 1-c, ORDER[1-c]-1)
    hits = [boundary(n, g, c, ORDER[c]-j) for j in range(1, t+1)]
    valid = [x for x in range(1 << n) if not any(x & a == a for a in avoid)
             and all(x & d for d in hits[0])]
    result = set()
    for rows in combinations_with_replacement(valid, t):
        if all(sum(not (x & d) for x in rows) < j
               for j in range(2, t+1) for d in hits[j-1]):
            common = (1 << n)-1
            for x in rows:
                common &= ~x
            result.add(common)
    return {p for p in result if not any(p != q and p & q == p for q in result)}


def decode(n, table):
    mask = (1 << n)-1

    def covered(c, t, p):
        return any(p & q == p for q in table[c, t])

    rows = tuple(x for x in range(mask+1) if covered(1, 1, x) and covered(0, 1, mask ^ x))
    doubles = tuple((x, y) for x, y in combinations_with_replacement(rows, 2)
                    if covered(0, 2, mask ^ (x | y)))
    return rows, doubles


def check():
    # Same minimal Y pairs, different safety for a larger Y set. Matched
    # indices 0->1->2 and 3->4; only the redundant arc 0->2 changes.
    def passing(extra):
        arcs = {(i, i) for i in range(5)} | {(0, 1), (1, 2), (3, 4)} | extra
        edges = [(i, j+5) for i, j in arcs]
        maximum = [set(t) for t in product(*[(i, 5+i) for i in range(5)])
                   if not any(i in t and j in t for i, j in edges)]

        def passes(row):
            return not any(i in row and j in row for i, j in edges) and all(row & t for t in maximum)

        return {pair for pair in combinations(range(10), 2) if passes(set(pair))}, passes({0, 7, 4, 8})

    pairs, ok = passing(set())
    more, blocked = passing({(0, 2)})
    assert pairs == more and ok and not blocked
    # For [3,4] these three bands suffice: every other demand has at
    # most one old site, and hence cannot use an old edge.
    tables = []
    for g in (112, 120):
        parent = add(5, g, 5)
        table = {(c, t): band(6, parent, c, t) for c, t in [(1, 1), (0, 1), (0, 2)]}
        assert decode(6, table) == signature(6, parent)
        tables.append(table)
    a, b = tables
    assert a[1, 1] == b[1, 1] and a[0, 1] == b[0, 1] and a[0, 2] != b[0, 2]
    assert (20, 34) not in decode(6, a)[1] and (20, 34) in decode(6, b)[1]
    print('One-sided and single-grade counterexamples checked. Graded signatures recovered.')


if __name__ == '__main__':
    check()
