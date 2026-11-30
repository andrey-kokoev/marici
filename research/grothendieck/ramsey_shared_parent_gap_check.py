"""Compare direct child legality with the missed-set test on all parents through 5 labels."""
from itertools import combinations


def legal(edges, vertices, k):
    return (not any(all(e in edges for e in combinations(t, 2)) for t in combinations(vertices, 3))
            and not any(all(e not in edges for e in combinations(t, 2)) for t in combinations(vertices, k)))


def check():
    cases = 0
    for n in range(6):
        old = range(n)
        pairs = list(combinations(old, 2))
        for mask in range(1 << len(pairs)):
            edges = {e for j, e in enumerate(pairs) if mask >> j & 1}
            for k in range(3, 7):
                if not legal(edges, old, k):
                    continue
                witnesses = [t for t in combinations(old, k-1) if edges.isdisjoint(combinations(t, 2))]
                counts = [0, 0]
                for row in range(1 << n):
                    s = {i for i in old if row >> i & 1}
                    child = edges | {(i, n) for i in s}
                    loose = legal(child, range(n+1), k+1)
                    strict = legal(child, range(n+1), k)
                    independent = all(not s.issuperset(e) for e in edges)
                    assert loose == independent
                    assert (loose and not strict) == (independent and any(s.isdisjoint(t) for t in witnesses))
                    if loose:
                        counts[int(not strict)] += 1
                    cases += 1
                if n == k == 4 and edges == {(0, 1), (0, 2), (0, 3)}:
                    assert counts == [7, 2]
    print(f'Checked {cases} parent-rule-row cases; star split: 7 shared, 2 new.')


if __name__ == '__main__':
    check()
