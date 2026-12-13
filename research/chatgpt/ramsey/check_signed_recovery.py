"""Check the [3,4] recovery example via monochromatic new-site tests."""
from itertools import combinations, combinations_with_replacement

V = frozenset(range(5))
PAIRS = tuple(combinations(V, 2))


def subsets(items):
    for size in range(len(items) + 1):
        for part in combinations(items, size):
            yield frozenset(part)


def signature(y):
    def has_y(s):
        return any(e in y for e in combinations(sorted(s), 2))

    if any(all(e in y for e in combinations(b, 2)) for b in combinations(V, 3)):
        return None
    if any(not has_y(b) for b in combinations(V, 4)):
        return None
    rows = {x for x in subsets(V) if not has_y(x)
            and all(has_y(b) for b in combinations(V - x, 3))}
    # Only N doubles can test a graph-dependent pair beyond the row tests.
    doubles = {(x, z) for x, z in combinations_with_replacement(sorted(rows, key=sorted), 2)
               if all(e in y for e in combinations(sorted(V - x - z), 2))}
    return rows, doubles


def check():
    g = frozenset({(0, 3), (0, 4), (1, 2)})
    rows, doubles = signature(g)
    direct_n = {e for e in PAIRS if any(set(e) <= x for x in rows)}
    direct_y = {e for e in PAIRS if any(set(e) <= V - x - z for x, z in doubles)}
    assert direct_n == {(1, 3), (1, 4), (2, 3), (2, 4), (3, 4)}
    assert direct_y == {(0, 3), (0, 4)}
    positive, exact = set(), set()
    for h in subsets(PAIRS):
        tests = signature(h)
        if tests is None:
            continue
        r, d = tests
        if rows <= r and doubles <= d:
            positive.add(h)
        if rows == r and doubles == d:
            exact.add(h)
    assert positive == {g | extra for extra in subsets([(0, 1), (0, 2)])
                        if len(extra) < 2}
    assert exact == {g}
    for i in (1, 2):
        pair = (frozenset({3}), frozenset({3 - i, 4}))
        flipped = signature(g | {(0, i)})
        assert flipped[0] == rows
        assert pair not in doubles and (pair in flipped[1] or pair[::-1] in flipped[1])
    print('Verified direct, positive-only and exact recovery conditions for [3,4].')


if __name__ == '__main__':
    check()
