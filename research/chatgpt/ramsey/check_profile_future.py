"""Check minimal joint obstructions against the independent profile recurrence."""
from itertools import combinations_with_replacement, product

from check_partner_cover import bounds, brute, covered, extend, project


def below(x, y):
    d, counts = x
    e, more = y
    return d & e == d and all(a <= b for a, b in zip(counts, more))


def minimal(items):
    items = set(items)
    return frozenset(x for x in items if not any(y != x and below(y, x) for y in items))


def blockers(full, family):
    # Minimal hitting sets of complements of maximal allowed sets.
    hits = {0}
    for a in family:
        edge = full ^ a
        choices = {x | (1 << i) for x in hits for i in range(full.bit_length()) if edge >> i & 1}
        hits = {x for x in choices if not any(y != x and y & x == y for y in choices)}
    return hits


def initial(full, upper, c, limit, cores):
    bad = set()
    for j in range(1, limit+1):
        for f in blockers(full, upper[c, j]):
            # Compute intersections only on the forbidden edge.
            for indices in combinations_with_replacement(range(len(cores)), j):
                missing = 0
                for i in indices:
                    missing |= f & ~cores[i]
                bad.add((missing, tuple(indices.count(i) for i in range(len(cores)))))
    return minimal(bad)


def step(bad, i, remaining):
    def residual(m):
        return tuple(max(0, x - (k == i)) for k, x in enumerate(m))
    return minimal((d, m) for d, counts in bad if sum(m := residual(counts)) <= remaining)


def verify(full, upper, c, limit):
    cores = sorted(full ^ a for a in upper[1-c, 1] if covered(full ^ a, upper[c, 1]))
    root = initial(full, upper, c, limit, cores)
    answers = {}
    def walk(seq, profile, bad):
        actual = project(profile, upper, c)
        zero = (0,) * len(cores)
        for d in range(full + 1):
            assert covered(d, actual) == (not any(below(x, (d, zero)) for x in bad))
        if len(seq) == limit:
            children = ()
        else:
            children = tuple(walk(seq+(i,), extend(profile, core), step(bad, i, limit-len(seq)-1))
                             for i, core in enumerate(cores))
        tree = (actual, children)
        answers[seq] = (tree, bad)
        return tree
    walk((), (frozenset({full}),), root)
    for depth in range(1, limit+1):
        pairs = [(x, y) for s, (x, y) in answers.items() if len(s) == depth]
        assert len(set(pairs)) == len({x for x, _ in pairs}) == len({y for _, y in pairs})
    return answers


def check():
    total = 0
    for orders in [(4, 4), (5, 3), (6, 3)]:
        for edge in (0, 1):
            old = brute((0, edge), orders)
            for p, c in product(range(4), range(2)):
                upper = bounds(2, old, p, orders)
                if upper is None:
                    continue
                states = verify(7, upper, c, orders[c]-2)
                total += len(states)
                if edge == 0 and p == 1 and c == 0 and orders == (6, 3):
                    assert states[0,0,0][0][0] == states[0,0,1][0][0] == {7}
                    assert states[0,0,0][1] != states[0,0,1][1]
                    assert states[0,0,1][1] == states[0,1,1][1]
                    assert states[0,0,0,0][0][0] == {5}
                    assert states[0,0,1,0][0][0] == {2, 5}
    print(f'{total} profile histories: every output and same-depth equivalence class matched')


if __name__ == '__main__':
    check()
