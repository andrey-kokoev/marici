"""Check projected clique witnesses independently against [3,4] futures."""
from itertools import combinations, combinations_with_replacement

from check_construction_memory import add, parents, signature

RULE = {1: 3, 0: 4}


def clique(g, sites, color):
    return all((g >> (j*(j-1)//2+i)) & 1 == color
               for i, j in combinations(sorted(sites), 2))


def routes(old, n, g, h):
    """A monochromatic suffix passes on g and completes a violation on h.

    g and h already include the same legal prefix on labels old,...,n-1.
    Return (color, old part, reused prefix part) for each feasible route.
    """
    for c, r in RULE.items():
        opposite = [set(s) for s in combinations(range(n), RULE[1-c]-1)
                    if clique(g, s, 1-c)]
        same = [(set(s), r-k) for k in range(1, r)
                for s in combinations(range(n), k) if clique(g, s, c)]
        for order in range(2, r):
            for s in combinations(range(n), order):
                if not clique(h, s, c) or clique(g, s, c):
                    continue
                # Neighborhoods in c. The opposite color can use only one
                # fresh site, since all fresh-fresh edges have color c.
                rows = [set(s) | set(extra)
                        for k in range(n-order+1)
                        for extra in combinations(set(range(n))-set(s), k)
                        if all(d & (set(s) | set(extra)) for d in opposite)]
                for block in combinations_with_replacement(rows, r-order):
                    if all(sum(b <= row for row in block) < need for b, need in same):
                        yield c, tuple(i for i in s if i < old), tuple(i for i in s if i >= old)
                        break


def check():
    # For each prefix compare every admitted pair. Bit 0 = Y at site 0.
    for plan in [(), (1,), (6,), (1, 6)]:
        states = {}
        for p in parents(4):
            n, g = 4, p
            for x in plan:
                if x not in signature(n, g)[0]:
                    break
                g = add(n, g, x)
                n += 1
            else:
                states[p] = g
        for g, h in combinations(states.values(), 2):
            separated = any(routes(4, n, g, h)) or any(routes(4, n, h, g))
            assert separated == (signature(n, g) != signature(n, h))
        for i, j in [(49, 50), (50, 49)]:
            pair = (0, 1 if i == 49 else 2)
            other = (0, 2 if i == 49 else 1)
            expected = set()
            if 6 not in plan:
                expected.add((0, pair, ()))
            if len(plan) < 2:
                expected.add((1, other, ()))
            assert set(routes(4, n, states[i], states[j])) == expected
    # Change only the mutual contact to Y. This protects the first group
    # but loses a distinction previously retained on the common domain.
    answers = {}
    for p in (49, 50, 51, 18, 19):
        assert 1 in signature(4, p)[0]
        h = add(4, p, 1)
        assert {6, 22} <= set(signature(5, h)[0])
        for row in (6, 22):
            answers[p, row] = signature(6, add(5, h, row))
    assert [answers[p, 22][0] for p in (49, 50, 51)] == [(5, 24), (3, 24), (24,)]
    assert answers[18, 6] != answers[19, 6]
    assert answers[18, 22] == answers[19, 22]
    # The same row 34 passes on both. Every surviving distinction reuses it.
    g, h = 77, 76
    assert signature(5, g)[0] == signature(5, h)[0]
    assert 24 in signature(5, g)[0]
    g, h = add(5, g, 24), add(5, h, 24)
    assert set(routes(5, 6, g, h)) == {(0, (0, 1), (5,))}
    assert not any(routes(5, 6, h, g))
    assert signature(6, g) == ((12, 20, 28), ()) and signature(6, h) == ((), ())
    print('Verified all four prefix comparisons, route losses, and mandatory reuse.')


if __name__ == '__main__':
    check()
