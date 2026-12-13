"""Classify a whole cut with one weighted score calculation per demand/total."""
from collections import Counter
from dataclasses import dataclass
from math import comb
from itertools import product

from check_profile_interface import classes, demands, feed, incidence, slice_rules, start
from check_profile_counts import advance, rules
from check_profile_future import bounds, brute, covered, initial, step


def volume(n, coords, h):
    labels = sum(i < n for i in coords)
    return (1 << labels) * comb(h+len(coords)-labels, h)


def scores(counts, tests, q):
    """One mass and a sparse witness for each joint score at exact total q."""
    groups = classes(counts, lambda i: tuple(e >> i & 1 for e, _ in tests))
    layer = {(0, (0,)*len(tests)): (1, {})}
    for pos, g in enumerate(groups):
        nxt = {}
        i = g[0]
        for (used, z), (mass, witness) in layer.items():
            values = (q-used,) if pos+1 == len(groups) else range(q-used+1)
            for v in values:
                new = tuple(min(k, x+v) if e >> i & 1 else x for x, (e, k) in zip(z, tests))
                key = (used+v, new)
                weight = mass * comb(v+len(g)-1, v)
                if key in nxt:
                    old, example = nxt[key]
                    nxt[key] = old+weight, example
                else:
                    nxt[key] = weight, {**witness, i: v}
        layer = nxt
    for (used, z), (mass, witness) in layer.items():
        if used == q:
            yield z, mass, witness


def columns(n, terms, h, past, records, remaining):
    counts = [i for i in remaining if i >= n]
    totals = {j-h+s[0] for _, j, _ in terms for s in records if h-s[0] <= j <= h}
    if not counts:
        totals &= {0}
    if not totals:
        return
    for d in demands(n, terms, past):
        for q in sorted(totals):
            # Each threshold addresses a set of records. Use two bit masks:
            # one for positive hits and one for blockers.
            positive, blocked = Counter(), Counter()
            for i, s in enumerate(records):
                pair = slice_rules(n, terms, h, past, s, d, q)
                if pair:
                    for family, masks in zip(pair, (positive, blocked)):
                        for test in family:
                            masks[test] |= 1 << i
            if not positive:
                continue
            tests = sorted(positive.keys() | blocked.keys())
            for z, mass, m in scores(counts, tests, q):
                yes = no = 0
                for test, value in zip(tests, z):
                    if value == test[1]:
                        yes |= positive[test]
                        no |= blocked[test]
                mask = yes & ~no
                if mask:
                    yield mask, mass, {**d, **m}


@dataclass
class Cut:
    rows: tuple            # (record, mass) for each live row class
    cols: Counter          # live column masks on the reduced rows, with masses
    dead_rows: int
    dead_cols: int
    probes: tuple          # (reduced column, one sparse distinguishing suffix)

    def pairs(self):
        return sum(w * sum(mass for i, (_, mass) in enumerate(self.rows) if mask >> i & 1)
                   for mask, w in self.cols.items())


def classify(n, terms, h, past, candidates, prefix, remaining):
    records = list(candidates)
    # Bit len(records) is a permanent rejecting row, not an extra assignment.
    blocks = [(1 << (len(records)+1))-1]
    masks = Counter()
    probes = []
    for mask, mass, witness in columns(n, terms, h, past, records, remaining):
        if mask not in masks:
            refined = [part for b in blocks for part in (b & mask, b & ~mask) if part]
            if len(refined) > len(blocks):
                probes.append((mask, witness))
            blocks = refined
        masks[mask] += mass
    live = [b for b in blocks if not b >> len(records)]
    rows = tuple((records[(b & -b).bit_length()-1], sum(candidates[s] for i, s in enumerate(records)
                                                        if b >> i & 1)) for b in live)
    def reduce_mask(mask):
        return sum(1 << i for i, b in enumerate(live) if b & mask)
    cols = Counter({reduce_mask(mask): w for mask, w in masks.items()})
    assert len(cols) == len(masks) and len(probes) <= len(rows)
    return Cut(rows, cols, volume(n, prefix, h)-sum(w for _, w in rows),
               volume(n, remaining, h)-sum(cols.values()),
               tuple((reduce_mask(mask), w) for mask, w in probes))


def sweep(n, cores, h, state, order):
    assert sorted(order) == list(range(n+len(cores)))
    terms = incidence(n, cores, state)
    candidates = Counter({start(terms, h): 1})
    past = 0
    for pos in range(len(order)+1):
        cut = classify(n, terms, h, past, candidates, order[:pos], order[pos:])
        yield cut
        if pos == len(order):
            break
        i = order[pos]
        candidates = Counter()
        for s, mass in cut.rows:
            for v in range(2 if i < n else s[0]+1):
                candidates[feed(n, terms, past, s, i, v)] += mass
        past |= 1 << i


def verify(n, cores, h, state, order, expected):
    words = [tuple((d >> i & 1) if i < n else m[i-n] for i in order) for d, m in expected]
    for pos, cut in enumerate(sweep(n, cores, h, state, order)):
        assert cut.pairs() == len(words)
        # The oracle groups explicit words in both directions, independently.
        rows, cols = {}, {}
        for w in words:
            rows.setdefault(w[:pos], set()).add(w[pos:])
            cols.setdefault(w[pos:], set()).add(w[:pos])
        row_groups = Counter(map(frozenset, rows.values()))
        assert cut.dead_rows == volume(n, order[:pos], h)-len(rows)
        assert cut.dead_cols == volume(n, order[pos:], h)-len(cols)
        assert len(cut.rows) == len(row_groups)
        probes = [(mask, tuple(d.get(i, 0) for i in order[pos:])) for mask, d in cut.probes]
        ids = {tuple(mask >> i & 1 for mask, _ in probes): i for i in range(len(cut.rows))}
        assert len(ids) == len(cut.rows) and not any(not any(sig) for sig in ids)
        def identify(lang):
            return ids[tuple(w in lang for _, w in probes)]
        for lang, mass in row_groups.items():
            assert cut.rows[identify(lang)][1] == mass
        assert cut.cols == Counter(sum(1 << i for i in {identify(rows[x]) for x in group})
                                   for group in cols.values())
    return len(order)+1


def check():
    stats = [0, 0]
    for orders in [(4, 4), (5, 3), (6, 3)]:
        for edge in (0, 1):
            old = brute((0, edge), orders)
            for p, c in product(range(4), range(2)):
                upper = bounds(2, old, p, orders)
                if upper is None:
                    continue
                cores = sorted(7 ^ a for a in upper[1-c, 1] if covered(7 ^ a, upper[c, 1]))
                h = orders[c]-2
                def walk(state, expected, left):
                    stats[0] += 1
                    order = tuple(range(3+len(cores)))
                    for perm in (order, order[::-1], order[::2]+order[1::2]):
                        stats[1] += verify(3, cores, left, state, perm, expected)
                    if left:
                        for i, k in enumerate(cores):
                            walk(advance(state, k, left-1), step(expected, i, left-1), left-1)
                walk(rules(7, upper, c, h), initial(7, upper, c, h, cores), h)
    print('histories, cuts with both partitions checked:', *stats)
    # Test both extremes of the empty cut, including a zero-grade hit.
    verify(0, [], 0, set(), (), set())
    verify(0, [], 0, {(0, 0, 0)}, (), {(0, ())})
    n = 3
    cores = [7, 56] + [63 ^ (9 << i) for i in range(n)]
    upper = {(0, 1): {63}, (0, 2): {63},
             (0, 3): {63 ^ (1 << i) ^ (8 << j) for i, j in product(range(n), repeat=2)}}
    words = initial(63, upper, 0, n, cores)
    for order in (tuple(range(11)), (6, 7, 0, 3, 8, 1, 4, 9, 2, 5, 10)):
        def run(perm):
            return list(sweep(6, cores, n, {(0, 7, n), (0, 56, n)}, perm))
        for perm in (order, order[::-1]):
            verify(6, cores, n, {(0, 7, n), (0, 56, n)}, perm, words)
        cuts = run(order)
        for x, y in zip(cuts, reversed(run(order[::-1]))):
            assert x.pairs() == y.pairs() == 68
            assert x.dead_rows == y.dead_cols and x.dead_cols == y.dead_rows
            assert sorted(w for _, w in x.rows) == sorted(y.cols.values())
            assert sorted(w for _, w in y.rows) == sorted(x.cols.values())
        print('crown: live rows, columns, probes', [(len(x.rows), len(x.cols), len(x.probes)) for x in cuts])
    n = 20
    cores = [3] + [1 << i for i in range(2, n)]
    for pos, cut in enumerate(sweep(n, cores, n-2, {(0, 3, n-2)}, tuple(range(2*n-1)))):
        assert cut.pairs() == comb(2*n-4, n-2)
        if pos == n:
            print('single edge: pairs, live row masses, column masses', cut.pairs(),
                  [w for _, w in cut.rows], sorted(cut.cols.values()))


if __name__ == '__main__':
    check()
