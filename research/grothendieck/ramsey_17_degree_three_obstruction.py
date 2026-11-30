"""Verify the six local cases excluding a degree-three label at (3,6), n=17."""
from itertools import combinations

V = range(13)
positive = {1, 5, 8, 12}
independent = {frozenset(s) for k in (2, 3, 4) for s in combinations(V, k)
               if all((i-j) % 13 not in positive for i, j in combinations(s, 2))}
windows = [frozenset((i + d*j) % 13 for j in range(4))
           for d in (2, 3) for i in V]
assert len(set(windows)) == 26 and set(windows) <= independent

# Representatives up to translation and multiplication by 1, -1, 5, -5.
expected = {
    (0, 2): [(1, 3, 7, 10), (1, 5, 8, 12)],
    (0, 4): [(5, 12)],
    (0, 2, 4): [(5, 12), (1, 3, 7, 10)],
    (0, 2, 6): [(1, 5), (1, 7)],
    (0, 2, 4, 6): [(1, 5), (1, 7), (5, 12)],
    (0, 2, 6, 9): [(1, j) for j in (3, 4, 5, 7, 8, 10, 11, 12)],
}
seen = set()
for rep, minimal in expected.items():
    orbit = {frozenset((a*i+b) % 13 for i in rep) for a in positive for b in V}
    assert not seen & orbit
    seen |= orbit
    A = frozenset(rep)
    partners = {B for B in independent if not A & B and all((A | B) & W for W in windows)}
    assert {B for B in partners if not any(C < B for C in partners)} == set(map(frozenset, minimal))
    for B, C in combinations(partners, 2):
        if B & C:
            continue
        assert rep in ((0, 2, 4), (0, 2, 4, 6))
        assert not (B | C) & {0, 2, 4, 6}
    print(rep, len(orbit), len(partners), minimal)
assert seen == independent
