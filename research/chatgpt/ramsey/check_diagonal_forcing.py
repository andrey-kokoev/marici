"""Test forced growth without target orders. Alternatives invert on unmarked graphs."""
from itertools import combinations
from check_frontier_diagonal_full_tour import state, up, graph
from check_tour_double_saturation import search
from diagonal_return import unmarked_parent


def monochrome(g, vertices, color, size):
    for q in combinations(vertices, size):
        if all((j in g[i]) == color for i, j in combinations(q, 2)):
            yield q


def rows(g, target):
    # Each old monochromatic (k-1)-clique excludes one constant row restriction.
    clauses = []
    for color, k in zip((1, 0), target):
        assert not any(monochrome(g, g, color, k))
        clauses.extend((color, q) for q in monochrome(g, g, color, k-1))
    return search(clauses, len(g))


def grow(g, target, universal):
    # One color to the source, the opposite color within the new block.
    h = {i: ns.copy() for i, ns in g.items()}
    while True:
        options = set(rows(h, target))
        if not options:
            return h
        row = tuple(universal if i in g else not universal for i in range(len(h)))
        if row not in options:
            raise ValueError('Block stopped before saturation')
        v = len(h)
        h[v] = {i for i, bit in enumerate(row) if bit}
        for w in h[v]:
            h[w].add(v)


def profile(g, p):
    return sorted(len(g[i] & p) for i in p)


def recover(g, degrees):
    p, = (set(q) for q in combinations(g, len(degrees)) if profile(g, set(q)) == degrees)
    return {v: g[v] & p for v in p}


def flips(g, old, target):
    for i, j in combinations(g, 2):
        if i in old and j in old:
            continue
        color = j not in g[i]
        common = {v for v in set(g)-{i,j} if (v in g[i]) == (v in g[j]) == color}
        if not any(monochrome(g, common, color, target[not color]-2)):
            h = {v: ns.copy() for v, ns in g.items()}
            h[i] ^= {j}
            h[j] ^= {i}
            yield (i, j), h


def run():
    s = state({i: {(i-1)%5, (i+1)%5} for i in range(5)}, (0, 1), None)
    for target in [(3, 4), (4, 4), (4, 5)]:
        old = graph(s)
        s = up(s)
        ref = graph(s)
        first = sum(1 for _ in rows(old, target))
        assert next(rows(ref, target), None) is None
        # Try a disjoint clique or a fully joined independent set.
        universal = target == (4, 4)
        alt = grow(old, target, universal)
        recovered = recover(alt, profile(old, set(old)))
        assert recovered == old and grow(recovered, target, universal) == alt
        assert len(alt) != len(ref)
        print(target, 'first rows', first, 'saturated orders', len(ref), len(alt))
        edits = list(flips(ref, old, target))
        for edge, h in edits:
            assert next(rows(h, target), None) is None
            if len(h) == 24:
                assert recover(h, profile(old, set(old))) == old
                try:
                    unmarked_parent(h)
                except ValueError:
                    print('changed 24: unique parent, standard mark recovery failed')
                else:
                    raise AssertionError('Unexpected mark recovery')
        print('legal single flips preserving source:', [e for e, _ in edits])


if __name__ == '__main__':
    run()
