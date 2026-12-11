"""Recover the (L,d,a)=(5,0,3) weight terms from subgroup-fixed counts.

Run: python research/grothendieck/ramsey_fixed_start_symmetry_terms.py
No shape catalogue, finish table, or external packages are needed.
"""
from collections import Counter
from itertools import combinations, permutations


def subgroups(product):
    """Generate all actual subgroups, not just their conjugacy classes."""
    trivial = frozenset({0})  # permutations() puts the identity first
    groups = [trivial]
    seen = {trivial}
    for group in groups:
        for g in range(len(product)):
            if g in group:
                continue
            generators = (*group, g)
            queue = [0]
            generated = {0}
            for x in queue:
                for y in generators:
                    z = product[x][y]
                    if z not in generated:
                        generated.add(z)
                        queue.append(z)
            child = frozenset(generated)
            if child not in seen:
                groups.append(child)
                seen.add(child)
    return sorted(groups, key=len, reverse=True)


def recover():
    vertices = range(4)  # delete the isolated root
    perms = list(permutations(vertices))
    product = [[perms.index(tuple(p[q[i]] for i in vertices)) for q in perms] for p in perms]
    edges = list(combinations(vertices, 2))
    edge_maps = [[edges.index(tuple(sorted((p[u], p[v])))) for u, v in edges] for p in perms]
    triples = [sum(1 << edges.index(e) for e in combinations(t, 2)) for t in combinations(vertices, 3)]
    exact = {}
    by_order = Counter()
    for group in subgroups(product):
        orbits = {frozenset(edge_maps[g][i] for g in group) for i in range(len(edges))}
        masks = [0]
        for orbit in orbits:
            bits = sum(1 << i for i in orbit)
            masks += [m | bits for m in masks]
        # Both signs must occur in each triple: no positive or negative triangle.
        fixed = sum(all(0 < (m & t) < t for t in triples) for m in masks)
        exact[group] = fixed - sum(n for k, n in exact.items() if group < k)
        assert exact[group] >= 0
        if exact[group]:
            by_order[len(group)] += exact[group]
    terms = {}
    for s, n in by_order.items():
        terms[s], remainder = divmod(s * n, len(perms))
        assert not remainder
    return len(exact), dict(sorted(by_order.items())), dict(sorted(terms.items()))


if __name__ == '__main__':
    groups, labeled, terms = recover()
    assert (groups, labeled, terms) == (30, {2: 12, 8: 6}, {2: 1, 8: 2})
    print(f'{groups} subgroups; finishes by stabilizer order: {labeled}; shapes by order: {terms}')
