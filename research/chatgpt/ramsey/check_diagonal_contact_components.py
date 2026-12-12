"""Compare legal one-contact components with the source fixed at each route stage."""
from collections import Counter
from itertools import combinations

from check_diagonal_forcing import flips, rows
from check_frontier_diagonal_full_tour import graph, state, up


def edges(g):
    return frozenset((i, j) for i in g for j in g[i] if i < j)


def component(g, old, target):
    queue = [g]
    seen = {edges(g)}
    for h in queue:
        for _, other in flips(h, old, target):
            key = edges(other)
            if key not in seen:
                seen.add(key)
                queue.append(other)
    return seen


def analyze(g, old, target):
    family = component(g, old, target)
    pairs = set(combinations(g, 2)) - set(combinations(old, 2))
    yes = pairs.intersection(*family)
    no = pairs - set().union(*family)
    optional = pairs - yes - no
    excluded = set()
    for a, b in combinations(sorted(optional), 2):
        values = {(a in h, b in h) for h in family}
        if (True, True) not in values:
            excluded.add((a, b))
        assert {(False, False), (True, False), (False, True)} <= values
    if len(g) == 8:
        # The new sites form a fixed path. Its center can touch at most one
        # old site, and each old site can touch at most one new site.
        new = set(g) - set(old)
        center, = [v for v in new if len(g[v] & new) == 2]
        assert yes | no == set(combinations(sorted(new), 2))
        assert excluded == {(a, b) for a, b in combinations(sorted(optional), 2)
                            if a[0] == b[0] or (a[1] == b[1] and
                            (a[1] == center or b[0] in old[a[0]]))}
    # Outside the component, renaming only new sites can vary every pair
    # when each old row and the new block both contain both colors.
    new = set(g) - set(old)
    if len(g) > 8:
        assert all(0 < len(g[v] & new) < len(new) for v in old)
        assert {j in g[i] for i, j in combinations(new, 2)} == {False, True}
    return len(family), len(yes), len(no), len(optional), len(excluded)


def all_eights(g):
    if len(g) == 8:
        yield g
        return
    for row in rows(g, (3, 4)):
        h = {v: ns.copy() for v, ns in g.items()}
        n = len(g)
        h[n] = {i for i, bit in enumerate(row) if bit}
        for v in h[n]:
            h[v].add(n)
        yield from all_eights(h)


def run():
    seed = {i: {(i-1)%5, (i+1)%5} for i in range(5)}
    remaining = {edges(g): g for g in all_eights(seed)}
    assert len(remaining) == 150
    centers = set()
    while remaining:
        g = next(iter(remaining.values()))
        family = component(g, seed, (3, 4))
        assert len(family) == 50 and family <= remaining.keys()
        center, = [v for v in set(g)-set(seed) if len(g[v]-set(seed)) == 2]
        centers.add(center)
        for key in family:
            del remaining[key]
    assert len(centers) == 3
    print('All labeled eights: 150 = 3 components of 50, one per path center.')
    results = Counter()
    for i in seed:
        for j in sorted(seed[i]):
            s = state(seed, (i, j), None)
            for target in [(3, 4), (4, 4), (4, 5)]:
                old = graph(s)
                s = up(s)
                results[target, analyze(graph(s), old, target)] += 1
    assert len(results) == 3 and set(results.values()) == {10}
    for (target, stats), count in results.items():
        print(target, 'states, fixed Y, fixed N, optional, exclusions:', stats, 'marks:', count)


if __name__ == '__main__':
    run()
