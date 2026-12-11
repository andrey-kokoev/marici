"""Check extensions of the fixed complement lift, not general Ramsey colorings."""
from collections import Counter
from itertools import combinations, product

# Positions follow the derived pentagon walk in PairForwardSeed.at.
roles = [(layer, i) for layer in ('old', 'arm') for i in range(5)] + [('hub', None)]
X = range(len(roles))


def edge(i, j):
    (a, x), (b, y) = roles[i], roles[j]
    if 'hub' in (a, b):
        return 'arm' in (a, b)
    neighbors = (x-y) % 5 in (1, 4)
    return neighbors if a == b == 'old' else not neighbors  # distinct sites only


def bit(m, i):
    return (m >> i) & 1


def check():
    triangles = [(t, edge(*t[:2])) for t in combinations(X, 3)
                 if len({edge(i, j) for i, j in combinations(t, 2)}) == 1]
    rows = [m for m in range(1 << len(X))
            if not any(all(bit(m, i) == k for i in t) for t, k in triangles)]

    def links(a, b):
        return [k for k in (0, 1) if not any(edge(i, j) == k and
                all(bit(m, x) == k for m in (a, b) for x in (i, j))
                for i, j in combinations(X, 2))]

    # Distinct guests with identical inherited rows must be tested too.
    assert all(not links(m, m) for m in rows)
    allowed = {(a, b): links(a, b) for a, b in combinations(rows, 2)}
    counts = Counter()

    def grow(B, candidates, E):
        counts[len(B)] += 1
        for j, b in enumerate(candidates):
            for e in product(*(allowed[a, b] for a in B)):
                # Two guests and two inherited sites were tested by links.
                if any(e[i] == e[h] == E[h, i] and any(all(bit(m, x) == e[i]
                       for m in (B[i], B[h], b)) for x in X)
                       for h, i in combinations(range(len(B)), 2)):
                    continue
                if any(e[h] == e[i] == e[t] == E[h, i] == E[h, t] == E[i, t]
                       for h, i, t in combinations(range(len(B)), 3)):
                    continue
                grow(B + [b], [c for c in candidates[j+1:] if allowed[b, c]],
                     E | {(i, len(B)): k for i, k in enumerate(e)})

    grow([], rows, {})
    return counts


if __name__ == '__main__':
    result = check()
    print(sorted(result.items()))
    assert result == {0: 1, 1: 102, 2: 1585, 3: 180}
