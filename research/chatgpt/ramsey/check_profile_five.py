"""Check the 12-site witness independently of the Rust graph search."""
from itertools import combinations

from check_profile_copies import inspect
from check_profile_reconstruction import bits, passes, permitted, transpose, verify_words


def mask(*sites):
    return sum(1 << i for i in sites)


def check():
    # Upper triangle, in site order. All unlisted contacts are Y.
    upper = [(1, 2, 5, 11), (3, 9), (4, 10), (4, 10), (11,), (6, 9),
             (7, 11), (8, 9), (10, 11), (), (), ()]
    adj = [0]*12
    for i, neighbours in enumerate(upper):
        for j in neighbours:
            assert i < j
            adj[i] |= 1 << j
            adj[j] |= 1 << i
    assert all(not adj[i] & adj[j] for i, j in combinations(range(12), 2) if adj[i] >> j & 1)
    crown, h, maxima, cores, rows, reduced = inspect(adj)
    assert not crown and h == 5 and len(maxima) == 8
    assert all(any(not m & t for t in maxima) for m in maxima)
    classes = [mask(9, 10, 11), mask(0, 3, 7), mask(1, 8), mask(2, 6), mask(4, 5)]
    labels = [next(j for j, v in enumerate(classes) if v >> i & 1) for i in range(12)]
    expected = {mask(9, 10, 11): 1, mask(0, 3, 7): 2, mask(1, 2, 6): 12, mask(4, 5, 8): 20}
    assert set(cores) == set(expected)
    for k, rejected in expected.items():
        assert mask(*(i for i, a in enumerate(adj) if not a & k)) == sum(classes[j] for j in bits(rejected))
    table = [31 ^ r for r in expected.values()]
    assert len(rows) == len(reduced) == 4 and len(transpose(rows, 12)) == 5
    assert verify_words(table, (labels, adj, h, cores)) == 34
    assert passes(table, permitted(table, 5))
    other = sorted(transpose(table, 5))
    assert 3 in other and 7 in other and not passes(other, permitted(other, 4))
    print('12 sites, h=5, 8 maximum sets, 4 cores, 34 minimal words')
    print('row masks:', table, 'transpose masks:', other)


if __name__ == '__main__':
    check()
