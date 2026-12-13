"""Check the full signed class of a live [3,4] example. Y = 1."""
from itertools import combinations, permutations

V = frozenset(range(7))
CORE = V - {4, 5}
EDGES = set(combinations(sorted(V), 2))
ROWS = {frozenset({4, 5}), frozenset({4, 5, 6})}


def pairs(s):
    return set(combinations(sorted(s), 2))


def clique(edges, sites, size):
    return any(pairs(b) <= edges for b in combinations(sites, size))


def candidates():
    # Row 45 forces the core to have no N triangle. Legality also
    # excludes Y triangles. Hence it is a five-cycle in Y. Row 456
    # forces all mutual edges of 456 to N. Vary all remaining edges.
    free = sorted(EDGES - pairs(CORE) - pairs({4, 5, 6}))
    for p in permutations(range(4)):
        if p[0] > p[-1]:  # remove reversal of the cycle through 6
            continue
        cycle = {tuple(sorted(e)) for e in zip((6,) + p, p + (6,))}
        for mask in range(1 << len(free)):
            yield cycle | {e for j, e in enumerate(free) if mask >> j & 1}


def belongs(y):
    n = EDGES - y
    if clique(y, V, 3) or clique(n, V, 4):
        return False
    for k in range(8):
        for part in combinations(V, k):
            x = frozenset(part)
            passes = not (pairs(x) & y or clique(n, V - x, 3))
            if passes != (x in ROWS):
                return False
    # Any two passing rows share Y site 4 and have all of 0123 in
    # common in N. An N edge there blocks the mutual N choice too.
    assert pairs(range(4)) & n
    return True


def check():
    group = [y for y in candidates() if belongs(y)]
    assert len(group) == 24
    assert {(0, 3), (0, 5), (0, 6), (1, 2), (1, 4), (1, 6), (2, 3), (2, 5), (3, 4)} in group
    table = set()
    for g in group:
        a, b, x, y = (int(e in g) for e in [(0, 1), (0, 4), (2, 3), (1, 4)])
        table.add((a, b, x, y))
        assert y == (b ^ (a | x))
    assert table == {(a, b, x, b ^ (a | x)) for a in (0, 1) for b in (0, 1)
                     for x in (0, 1)}
    print(sorted(table))


if __name__ == '__main__':
    check()
