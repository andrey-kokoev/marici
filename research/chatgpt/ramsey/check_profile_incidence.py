"""Realize a Boolean table as a legal grade-one cut, including multiplicities."""
from collections import Counter
from itertools import product

from check_partner_sets import maximal
from check_profile_counts import rules
from check_profile_future import bounds, covered, initial
from check_profile_joint import classify, columns, feed, incidence, start


def check_table(rows, q):
    p = len(rows)
    n = p+q
    assert p and q and all(0 <= x < 1 << q for x in rows)
    full = (1 << n)-1
    # Left sites first. Add the final right site by the ordinary transfer.
    graph = (0,)*p + tuple(sum(1 << i for i, row in enumerate(rows) if row >> j & 1)
                           for j in range(q))
    old = full >> 1
    independent = {x for x in range(old+1) if not any(x >> b & 1 and x & a
                                                      for b, a in enumerate(graph[:-1]))}
    # With one or two new sites the parent has at most n+1 sites, below
    # the Y limit. Higher parent grades do not enter grade-one outputs.
    parent = {(1, 1): maximal(independent), (0, 1): {old}, (0, 2): {old}}
    parent.update({(0, j): frozenset() for j in range(3, n+1)})
    upper = bounds(n-1, parent, graph[-1], (n+2, 3))
    assert upper is not None and upper[0, 1] == {full}
    cores = [full ^ y for y in upper[0, 1] if covered(full ^ y, upper[1, 1])]
    assert cores == [0]  # One occurrence of the empty core, not zero occurrences.
    words = initial(full, upper, 1, 1, cores)
    assert words == {((1 << i) | (1 << (p+j)), (1,)) for i, row in enumerate(rows)
                     for j in range(q) if row >> j & 1}

    # Feed every prefix, not just prefixes known to have a live extension.
    prefix = (n, *range(p))
    remaining = tuple(range(p, n))
    terms = incidence(n, cores, rules(full, upper, 1, 1))
    candidates = Counter()
    for v, demand in product(range(2), range(1 << p)):
        state, past = start(terms, 1), 0
        for i in prefix:
            state = feed(n, terms, past, state, i, v if i == n else demand >> i & 1)
            past |= 1 << i
        candidates[state] += 1
    cut = classify(n, terms, 1, past, candidates, prefix, remaining)
    weights = Counter(rows)
    weights.pop(0, None)
    assert cut.pairs() == len(words)
    assert cut.dead_rows == (2 << p)-sum(weights.values())
    names = [0]*len(cut.rows)
    for mask, mass, suffix in columns(n, terms, 1, past, [s for s, _ in cut.rows], remaining):
        assert mass == 1 and sum(suffix.values()) == 1
        bit = sum(v << (i-p) for i, v in suffix.items())
        for i in range(len(names)):
            if mask >> i & 1:
                names[i] |= bit
    assert len(names) == len(weights)
    assert {x: w for x, (_, w) in zip(names, cut.rows)} == weights
    expected = Counter(sum(1 << i for i, x in enumerate(names) if x >> j & 1) for j in range(q))
    expected.pop(0, None)
    assert cut.cols == expected and cut.dead_cols == (1 << q)-sum(expected.values())
    return len(cut.rows), len(cut.cols), cut.pairs()


def check():
    total = 0
    for p, q in product(range(1, 4), repeat=2):
        for rows in product(range(1 << q), repeat=p):
            check_table(rows, q)
            total += 1
    print('tables with 1 to 3 rows and columns:', total)
    assert check_table([1, 2, 4, 7], 3) == (4, 3, 6)
    assert check_table([3, 3, 4, 7, 7, 7], 3) == (3, 2, 14)
    print('private rows plus triple, weighted example: passed')


if __name__ == '__main__':
    check()
