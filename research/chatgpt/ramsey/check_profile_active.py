"""Grade-one incidence with compulsory singleton N cores, [p+q+2,4]."""
from collections import Counter
from itertools import combinations, product

from check_partner_sets import maximal
from check_profile_counts import rules
from check_profile_future import bounds, covered, initial
from check_profile_joint import classify, columns, feed, incidence, start


def check_table(rows, q):
    p = len(rows)
    b = p+q
    n = 2*b+1
    base = (1 << b)-1
    full = (1 << n)-1
    old = full >> 1
    guards = [1 << i for i in range(b, n)]
    edges = {(1 << i) | (1 << (p+j)) for i, row in enumerate(rows)
             for j in range(q) if row >> j & 1}
    parent_edges = edges | {g | (1 << i) for g in guards[:-1] for i in range(b)}
    triangles = {x | y | z for x, y, z in combinations((1 << i for i in range(n-1)), 3)
                 if {x | y, x | z, y | z} <= parent_edges}
    # The parent has no Y clique of size b+1. For two linked N rows,
    # repeat any independent set. For two linked Y rows omit one site
    # per size-b Y clique; even in the zero table this takes at most two.
    independent = {x for x in range(old+1) if not any(x & e == e for e in parent_edges)}
    large = {x for x in independent if x.bit_count() >= b}
    assert large == ({old ^ base} if edges else {old ^ base, base})
    parent = {(0, 1): {old},
              (0, 2): maximal({x for x in range(old+1) if all(x & y != y for y in large)}),
              (1, 1): maximal({x for x in range(old+1) if not any(x & t == t for t in triangles)}),
              (1, 2): maximal(independent)}
    # No higher grade enters the grade-one transfer.
    parent.update({(0, j): frozenset() for j in range(3, b+1)})
    upper = bounds(n-1, parent, base, (b+2, 4))
    assert upper is not None
    cores = sorted(full ^ y for y in upper[0, 1] if covered(full ^ y, upper[1, 1]))
    assert cores == guards
    state = rules(full, upper, 1, 1)
    assert state == {(0, g | e, 1) for g in guards for e in edges}
    words = initial(full, upper, 1, 1, cores)
    assert words == {(e, tuple(int(g == a) for g in guards)) for a in guards for e in edges}

    # Feed the distinct live prefixes from the explicit basis, not the
    # exponential dead part. Reconstruct every column on the reduced rows.
    prefix = (*range(n, n+len(cores)), *range(b, n), *range(p))
    remaining = tuple(range(p, b))
    past = sum(1 << i for i in prefix)
    terms = incidence(n, cores, state)
    candidates = Counter()
    for demand, counts in {(d & past, c) for d, c in words}:
        seen, s = 0, start(terms, 1)
        for i in prefix:
            s = feed(n, terms, seen, s, i, counts[i-n] if i >= n else demand >> i & 1)
            seen |= 1 << i
        assert seen == past
        candidates[s] += 1
    cut = classify(n, terms, 1, past, candidates, prefix, remaining)
    assert cut.pairs() == len(words)
    names = [0]*len(cut.rows)
    for mask, mass, suffix in columns(n, terms, 1, past, [s for s, _ in cut.rows], remaining):
        assert mass == sum(suffix.values()) == 1
        bit = sum(v << (i-p) for i, v in suffix.items())
        for i in range(len(names)):
            if mask >> i & 1:
                names[i] |= bit
    weights = Counter(x for x in rows if x)
    assert len(names) == len(weights)
    assert dict(zip(names, (w for _, w in cut.rows))) == {x: w*len(guards) for x, w in weights.items()}
    cols = Counter(sum(1 << i for i, x in enumerate(names) if x >> j & 1) for j in range(q))
    cols.pop(0, None)
    assert cut.cols == cols
    return len(cut.rows), len(cut.cols), cut.pairs()


if __name__ == '__main__':
    total = 0
    for p, q in product(range(1, 4), repeat=2):
        if p+q <= 5:
            for rows in product(range(1 << q), repeat=p):
                check_table(rows, q)
                total += 1
    print('tables checked:', total)
    assert check_table([1, 2, 4, 7], 3) == (4, 3, 48)
    print('triple: 4 rows, 3 columns, 48 accepted assignments')
