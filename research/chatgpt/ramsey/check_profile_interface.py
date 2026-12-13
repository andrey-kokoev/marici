"""Compare two cut records by joint incidence classes, without building suffix diagrams."""
from itertools import product
from math import comb
from random import Random

from check_profile_width import incidence, update
from check_profile_counts import advance, rules
from check_profile_future import bounds, brute, covered, initial, minimal, step


def start(terms, h):
    return h, tuple(((0, ()), frozenset()) for _ in terms)


def feed(n, terms, past, state, i, v):
    left, records = state
    result = []
    for rule, (b, s) in zip(terms, records):
        smaller = {update(rule, past, 1 << i, v, x) for x in s}
        if v:
            smaller.add(update(rule, past, 1 << i, v-1, b))
        smaller.discard(None)
        result.append((update(rule, past, 1 << i, v, b), frozenset(smaller)))
    return left - (v if i >= n else 0), tuple(result)


def classes(indices, signature):
    groups = {}
    for i in indices:
        groups.setdefault(signature(i), []).append(i)
    return tuple(tuple(g) for g in groups.values())


def demands(n, terms, past):
    # Equal columns in the mandatory and missing-label tests are all or none.
    masks = [a for a, _, _ in terms] + [f for _, _, edges in terms for _, f in edges]
    groups = classes((i for i in range(n) if not past >> i & 1),
                     lambda i: tuple(m >> i & 1 for m in masks))
    for bits in product(range(2), repeat=len(groups)):
        yield {i: v for g, v in zip(groups, bits) for i in g}


def reduce_hits(hits, q):
    # (E,k): at least k copies from E. Fix the suffix total q.
    hits = {(e, k) for e, k in hits if k <= q and (e or k <= 0)}
    if any(k <= 0 for _, k in hits):
        return frozenset({(0, 0)})
    return frozenset((e, k) for e, k in hits if not any(
        (f, j) != (e, k) and e & f == e and j <= k for f, j in hits))


def slice_rules(n, terms, h, past, state, d, q):
    if q > state[0]:
        return None
    for i, v in d.items():
        state = feed(n, terms, past, state, i, v)
        past |= 1 << i
    total = h-state[0]+q
    good, block = set(), set()
    for (_, j, edges), (b, smaller) in zip(terms, state[1]):
        if b is None or j > total:
            continue
        def residual(record):
            done, values = record
            pending = iter(values)
            eligible = 0
            for count, missing in edges:
                if count & past:
                    continue
                if not missing or next(pending):
                    eligible |= count
            return eligible, j-done
        # A lower-grade hit has an unused occurrence, so cannot be minimal.
        if j < total:
            block.add(residual(b))
        else:
            good.add(residual(b))
            block.update(map(residual, smaller))
    block = reduce_hits(block, q)
    good = reduce_hits(good, q)
    good = frozenset((e, k) for e, k in good if not any(
        e & f == e and j <= k for f, j in block))
    return (good, block) if good else None


def accepts(sliced, counts):
    if not sliced:
        return False
    def hit(family):
        return any(sum(v for i, v in counts.items() if e >> i & 1) >= k for e, k in family)
    return hit(sliced[0]) and not hit(sliced[1])


def representatives(counts, tests, q):
    # Each class contributes a multiple of its column. Keep one witness per
    # reachable capped score vector, at each exact number of copies used.
    groups = classes(counts, lambda i: tuple(e >> i & 1 for e, _ in tests))
    layer = {(0, (0,)*len(tests)): {}}
    for pos, group in enumerate(groups):
        i = group[0]
        nxt = {}
        for (used, scores), witness in layer.items():
            values = (q-used,) if pos+1 == len(groups) else range(q-used+1)
            for v in values:
                new = tuple(min(k, x+v) if e >> i & 1 else x
                            for x, (e, k) in zip(scores, tests))
                nxt.setdefault((used+v, new), {**witness, i: v})
        layer = nxt
    return layer.values()


def distinguish(n, size, terms, h, past, x, y):
    """Return a sparse distinguishing suffix; None means equivalent."""
    if x == y:
        return None
    counts = [i for i in range(n, size) if not past >> i & 1]
    totals = {j-h+s[0] for _, j, _ in terms for s in (x, y) if h-s[0] <= j <= h}
    if not counts:
        totals &= {0}
    for d in demands(n, terms, past):
        for q in sorted(totals):
            a, b = (slice_rules(n, terms, h, past, s, d, q) for s in (x, y))
            if a == b:
                continue
            tests = sorted({hit for side in (a, b) if side for family in side for hit in family})
            for m in representatives(counts, tests, q):
                if accepts(a, m) != accepts(b, m):
                    return {**d, **m}
    return None


def live_widths(n, cores, h, state, order):
    """Compute widths one layer at a time. No basis or suffix diagram is input."""
    terms = incidence(n, cores, state)
    dead = (0, tuple((None, frozenset()) for _ in terms))
    size = n+len(cores)
    assert sorted(order) == list(range(size))
    past = 0
    layer = [start(terms, h)]
    for i in order:
        candidates = {feed(n, terms, past, r, i, v) for r in layer
                      for v in range(2 if i < n else r[0]+1)}
        past |= 1 << i
        layer = [dead]
        for x in candidates:
            if all(distinguish(n, size, terms, h, past, x, y) is not None for y in layer):
                layer.append(x)
        layer = layer[1:]
        yield len(layer)


def check_cut(n, cores, h, state, expected, order):
    # Independent oracle: restrict the explicit basis to the prefix.
    terms = incidence(n, cores, state)
    words = frozenset(tuple((d >> i & 1) if i < n else m[i-n] for i in order)
                      for d, m in expected)
    layer = {start(terms, h): words}
    past = comparisons = merges = 0
    for pos, i in enumerate(order):
        nxt = {}
        for record, language in layer.items():
            for v in range(2 if i < n else record[0]+1):
                child = feed(n, terms, past, record, i, v)
                suffix = frozenset(w[1:] for w in language if w[0] == v)
                assert nxt.setdefault(child, suffix) == suffix
        past |= 1 << i
        # Include a dead record even if no dead prefix occurs at this cut.
        dead = (0, tuple((None, frozenset()) for _ in terms))
        assert not nxt.setdefault(dead, frozenset())
        reps = {}
        for record, lang in nxt.items():
            for rep, other in reps.items():
                comparisons += 1
                witness = distinguish(n, len(order), terms, h, past, record, rep)
                if witness is None:
                    assert lang == other
                    merges += bool(lang)
                    break
                word = tuple(witness.get(k, 0) for k in order[pos+1:])
                assert word in lang ^ other
            else:
                reps[record] = lang
        assert len(reps) == len(set(nxt.values()))
        layer = {r: lang for r, lang in reps.items() if lang}
    return comparisons, merges


def check():
    stats = [0, 0, 0]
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
                        comparisons, merges = check_cut(3, cores, left, state, expected, perm)
                        stats[1] += comparisons
                        stats[2] += merges
                    if left:
                        for i, k in enumerate(cores):
                            walk(advance(state, k, left-1), step(expected, i, left-1), left-1)
                walk(rules(7, upper, c, h), initial(7, upper, c, h, cores), h)
    print('histories, comparisons, distinct live records merged:', *stats)
    rng = Random(17)
    for _ in range(120):
        cores = rng.sample(range(8), 3)
        state = {(rng.randrange(8), rng.randrange(8), rng.randrange(4)) for _ in range(4)}
        expected = minimal((d, m) for d in range(8) for m in product(range(4), repeat=3)
                           if sum(m) <= 3 and any(not a & ~d and sum(
                               v for k, v in zip(cores, m) if not f & ~(k | d)) >= j
                               for a, f, j in state))
        check_cut(3, cores, 3, state, expected, rng.sample(range(6), 6))
    print('120 synthetic rule systems matched direct evaluation')
    from check_profile_width import diagram
    n = 3
    a, b = 7, 56
    cores = [a, b] + [63 ^ (9 << i) for i in range(n)]
    state = {(0, a, n), (0, b, n)}
    for order in (tuple(range(11)), (6, 7, 0, 3, 8, 1, 4, 9, 2, 5, 10)):
        widths = list(live_widths(6, cores, n, state, order))
        assert widths == diagram(6, cores, n, state, order)[2][1:] + [1]
        print('crown peak live width:', max(widths))
    n = 20
    cores = [3] + [1 << i for i in range(2, n)]
    terms = incidence(n, cores, {(0, 3, n-2)})
    def prefix(u, v):
        past, state = 0, start(terms, n-2)
        for i, value in enumerate([1, 1]+[0]*(n-2)+[u, v]):
            state = feed(n, terms, past, state, i, value)
            past |= 1 << i
        return past, state
    past, x = prefix(1, 1)
    _, y = prefix(0, 2)
    assert x != y and distinguish(n, n+len(cores), terms, n-2, past, x, y) is None
    assert slice_rules(n, terms, n-2, past, x, {}, 16) == slice_rules(n, terms, n-2, past, y, {}, 16)
    print('equal live suffixes per record:', comb(16+17-1, 16))


if __name__ == '__main__':
    check()
