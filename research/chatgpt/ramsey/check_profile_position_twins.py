"""Finite checks of the position-twin proof, not a general graph search."""
from itertools import combinations


def balanced(four, m):
    return (len(set(four)) == 4 and all(t.bit_count() % 2 == 0 for t in four)
            and all(sum(t >> i & 1 for t in four) == 2 for i in range(m)))


def boundary():
    # By permutation take position 4 open. A missing pair cannot differ
    # in exactly two joined positions. Test every allowed missing family.
    strings = [s for s in range(32) if s.bit_count() % 2 == 0]
    counts = []
    for k in range(6):
        count = 0
        for family in combinations(strings, k):
            if len({s ^ (1 << i) for s in family for i in range(4)}) != 4*k:
                continue
            count += 1
            assert k <= 4
            four = (0, 3, 5 | 24, 6 | 24)
            if k == 4:
                u, v = family[:2]
                diff = u ^ v
                a = (31 ^ diff) & ~u
                if a.bit_count() % 2:
                    a |= diff & -diff
                four = (u, v, a, a ^ diff)
            assert balanced(four, 5)
            assert any(all(t ^ shift not in family for t in four) for shift in strings)
        counts.append(count)
    print('m=5: allowed missing families of sizes 0 through 5:', counts)


def check(m):
    mask = (1 << m)-1
    strings = [s for s in range(mask+1) if s.bit_count() % 2 == 0]
    size = len(strings)
    # The two free positions are joined. Every open position is fixed.
    for i, j in combinations(range(m), 2):
        diff = (1 << i) | (1 << j)
        fixed = mask ^ diff
        for s in strings:
            t = s ^ diff
            if s >= t:
                continue
            chosen = fixed & ~s
            extensions = {u for u in strings if u & fixed == chosen}
            assert len(extensions) == 2
            missed = {u for u in strings if u not in extensions and (u ^ chosen) & fixed == fixed}
            assert missed == {s, t}
    # A site skipping i is compatible with the odd assignment. Check the
    # complementary row and both possible one-position maxima at i.
    for i in range(m):
        bit = 1 << i
        for v in (0, bit):
            forced = set()
            for s in strings:
                if s & bit == v:
                    continue
                r = s ^ bit
                assert r & bit == v and s & bit == bit ^ v
                missed = [t for t in strings if t != s and t ^ r == mask]
                assert missed == [mask ^ r]
                forced.update(missed)
            assert len(forced) == size//2
    print(f'm={m}: all joined pairs and single joined positions passed')


if __name__ == '__main__':
    boundary()
    for length in (5, 7, 9):
        check(length)
