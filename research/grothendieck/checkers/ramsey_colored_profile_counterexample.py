"""Verify two (3,4) parents with equal colored profiles but different extensions."""
from itertools import combinations


def check(edges):
    edges = {frozenset(e) for e in edges}
    V = range(1, 7)
    subsets = [frozenset(s) for r in range(7) for s in combinations(V, r)]
    blue = [s for s in subsets if not any(e <= s for e in edges)]
    red = [s for s in subsets if all(frozenset(e) in edges for e in combinations(s, 2))]
    assert max(map(len, red)) == 2 and max(map(len, blue)) == 3
    profile = [tuple(sum(len(s) == r for s in family) for r in (1, 2, 3)) for family in (red, blue)]
    rows = [s for s in blue if all(s & t for t in blue if len(t) == 3)]
    return profile, rows


if __name__ == '__main__':
    path = check([(i, i+1) for i in range(1, 6)])
    cycle_edge = check([(1,2), (2,3), (3,4), (4,1), (5,6)])
    assert path[0] == cycle_edge[0] == [(6,5,0), (6,10,4)]
    assert {1,4} in path[1] and len(path[1]) == 5 and not cycle_edge[1]
    print('Same profiles:', path[0], '; legal rows:', len(path[1]), len(cycle_edge[1]))
