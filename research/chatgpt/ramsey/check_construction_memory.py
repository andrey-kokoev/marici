"""Verify loss under two specified additions for [3,4] on four old sites."""
from functools import lru_cache
from itertools import combinations, combinations_with_replacement


@lru_cache(None)
def masks(n, k):
    # Edge ij, i<j, is bit j*(j-1)/2+i. In a row bit i means Y at i.
    return [(sum(1 << i for i in s),
             sum(1 << (j*(j-1)//2+i) for i, j in combinations(s, 2)))
            for s in combinations(range(n), k)]


def add(n, g, x):
    return g | (x << (n*(n-1)//2))


@lru_cache(None)
def signature(n, g):
    # On legal [3,4] parents, the only minimal rejection beyond one row
    # that can use an old edge is an N-linked pair of rows.
    pairs = masks(n, 2)
    triples = masks(n, 3)
    rows = tuple(x for x in range(1 << n)
                 if not any(g & e and x & p == p for p, e in pairs)
                 and not any(not g & e and not x & p for p, e in triples))
    doubles = tuple((x, y) for x, y in combinations_with_replacement(rows, 2)
                    if not any(not g & e and not (x | y) & p for p, e in pairs))
    return rows, doubles


def parents(n):
    for g in range(1 << (n*(n-1)//2)):
        if not any(g & e == e for _, e in masks(n, 3)) and not any(
                not g & e for _, e in masks(n, 4)):
            yield g


def check():
    states = list(parents(4))
    assert len({signature(4, g) for g in states}) == len(states)
    # Each single addition alone is injective on its legal domain.
    for x in (1, 6):
        domain = [g for g in states if x in signature(4, g)[0]]
        assert len({signature(5, add(4, g, x)) for g in domain}) == len(domain)
    # Site 4 has Y set {0}. Site 5 has Y set {1,2}, so 45 is N.
    groups = {}
    for g in states:
        if 1 not in signature(4, g)[0]:
            continue
        child = add(4, g, 1)
        if 6 not in signature(5, child)[0]:
            continue
        key = signature(6, add(5, child, 6))
        groups.setdefault(key, []).append(g)
    collisions = {k: v for k, v in groups.items() if len(v) > 1}
    assert collisions == {((24, 48, 56), ()): [49, 50, 51]}
    # Exactly bits 0 and 1 (contacts 01 and 02) can change within a group.
    assert {g ^ h for group in groups.values() for g, h in combinations(group, 2)} == {1, 2, 3}
    print('Single rows preserve all distinctions; unique joint collision:', collisions)


if __name__ == '__main__':
    check()
