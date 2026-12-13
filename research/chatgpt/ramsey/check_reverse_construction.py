"""Realize every binary contact relation by preservation alone under [3,4]."""
from itertools import combinations

from check_construction_memory import add, parents, signature


# Site 5 joins 2 in Y and 3,4 in N. Bits 0 and 1 are free.
# Each pair is indexed by the unique assignment on which it merges.
PAIRS = ((80, 136), (168, 336), (112, 392), (112, 120))


def check():
    legal = set(parents(5))
    loss = {}
    for g, h in PAIRS:
        assert g in legal and h in legal
        assert signature(5, g) != signature(5, h)
        for p in (g, h):
            assert set(range(4, 8)) <= set(signature(5, p)[0])
    for assignment in range(4):
        def future(g):
            return signature(6, add(5, g, 4 | assignment))

        loss[assignment] = {d for d, (g, h) in enumerate(PAIRS) if future(g) == future(h)}
        assert loss[assignment] == {assignment}
        # Only the last merge is nonterminal. The same rows alone also
        # occur for that parent pair at assignment 1, but doubles differ.
        rows, doubles = future(PAIRS[assignment][0])
        assert (rows, doubles) == (((18, 20, 22) if assignment == 3 else ()), ())
        if assignment == 1:
            a, b = map(future, PAIRS[3])
            assert a[0] == b[0] and a[1] != b[1]
    for size in range(5):
        for allowed in combinations(range(4), size):
            required = set(range(4)) - set(allowed)
            assert {x for x in loss if not loss[x] & required} == set(allowed)
    print('All four choices are legal on all seven parents. All 16 relations verified.')


if __name__ == '__main__':
    check()
