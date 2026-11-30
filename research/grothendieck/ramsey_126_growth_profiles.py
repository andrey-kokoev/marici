"""Necessary completion-count test for fixed-order reversible prefix maps."""
from collections import Counter
from itertools import combinations
from ramsey_126_incidence_bijection import edges, sources, targets


def profiles(family, n):
    result = Counter()
    for labels in combinations(range(1, 8), n):
        visible = edges(labels)
        sizes = Counter(g & visible for g in family)
        result[tuple(sorted(sizes.values()))] += 1
    return result


if __name__ == '__main__':
    S, T = set(sources()), set(targets())
    assert len(S) == len(T) == 126
    for n in (2, 3):
        s, t = profiles(S, n), profiles(T, n)
        print(n, 'source', s, 'target', t, 'common', s.keys() & t.keys(), sep='\n')
        assert (s.keys() & t.keys()) == ({(63, 63)} if n == 2 else set())
