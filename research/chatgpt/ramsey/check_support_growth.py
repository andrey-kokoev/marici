"""Exact [5,5] support audit on a fixed chain in catalogue host 0.

Run with Python 3.10+. Row masks use the current ordered old sites. Support
masks use indices into the current sorted legal rows, not graph labels.
"""
from collections import Counter
from dataclasses import dataclass
from functools import cache, reduce
from itertools import combinations
from operator import and_

from check_continuation import parent, append, rows, groups
from check_diagonal_double_twice import bad_cliques


CHAIN = (37, 38, 39, 40, 41, 14, 15, 17)
COLORS = (0, 1)  # N, Y


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def minimal(family):
    out = []
    for s in sorted(set(family), key=lambda s: (s.bit_count(), s)):
        if not any(s & t == t for t in out):
            out.append(s)
    return out


def transversals(signatures):
    """Each minimal forced alternative hits every realized row signature."""
    constraints = minimal(signatures)

    def visit(todo, chosen, excluded):
        if not todo:
            yield chosen
            return
        # Partition completions by the first selected bit of one unhit row.
        candidates = min(todo, key=lambda s: (s & ~excluded).bit_count()) & ~excluded
        for j in bits(candidates):
            bit = 1 << j
            new = chosen | bit
            # A test that has already lost its last private hit cannot
            # regain one by adding tests. The branch cannot be minimal.
            private = 0
            for s in constraints:
                hit = s & new
                if not hit & (hit-1):
                    private |= hit
            if private == new:
                yield from visit([s for s in todo if not s & bit], new, excluded)
            excluded |= bit
    return list(visit(constraints, 0, 0))


@dataclass
class Side:
    maximal: list[int]
    partners: list[int]
    forced: list[int]


def support_data(g, xs, c, *, count_covers=True):
    universe = (1 << len(xs)) - 1
    columns = [sum(1 << i for i, x in enumerate(xs) if x >> j & 1 == c)
               for j in range(len(g))]
    supports = set()
    for b, t in groups(g, 3):
        if b == c:
            a, d, e = bits(t)
            supports.add(columns[a] & columns[d] & columns[e])
    supports.discard(0)
    maximal = [universe ^ a for a in minimal(universe ^ t for t in supports)]
    signatures = [sum(1 << j for j, t in enumerate(maximal) if t >> i & 1)
                  for i in range(len(xs))]
    partners = []
    for i, sig in enumerate(signatures):
        possible = universe
        for j in bits(sig):
            possible &= ~maximal[j]
        # Direct test against all unreduced triangle supports.
        assert all(not (s & possible) for s in supports if s >> i & 1)
        partners.append(possible)
    # With no first move, report no active alternatives, not an empty clause.
    if not count_covers:
        return Side(maximal, partners, [])
    forced = transversals(signatures) if xs else []
    assert len(forced) == len(set(forced))
    for sig, possible in zip(signatures, partners):
        assert (not possible) == any(t & sig == t for t in forced)
    return Side(maximal, partners, forced)


def joint_certificates(data, dead):
    # Intersection = rows triggering every member of a forced alternative.
    # Count pairs of alternatives without constructing their Cartesian product.
    domains = []
    for side in data:
        dist = Counter()
        for t in side.forced:
            domain = reduce(and_, (side.maximal[j] for j in bits(t)), dead)
            if domain:
                dist[domain] += 1
        domains.append(dist)
    joint = Counter()
    for a, na in domains[0].items():
        for b, nb in domains[1].items():
            if a & b:
                joint[a & b] += na * nb
    assert all(any(s >> i & 1 for s in joint) for i in bits(dead))

    @cache
    def minimum(todo):
        if not todo:
            return 0
        pivot = todo & -todo
        return 1 + min(minimum(todo & ~s) for s in joint if s & pivot)

    # Independence is relative to the distinct domains, not to one chosen cover.
    private = sum(any(sum(t >> i & 1 for t in joint) == 1 for i in bits(s)) for s in joint)
    return sum(joint.values()), len(joint), private, minimum(dead)


@dataclass
class State:
    xs: list[int]
    data: list[Side]
    dead: int


def analyze(g, *, detail=True):
    xs = rows(g)
    data = [support_data(g, xs, c, count_covers=detail) for c in COLORS]
    dead = sum(1 << i for i in range(len(xs)) if not any(d.partners[i] for d in data))
    if detail:
        print(len(g), len(xs), [len(d.maximal) for d in data], [len(d.forced) for d in data],
              [d.partners.count(0) for d in data], dead.bit_count(), joint_certificates(data, dead))
    return State(xs, data, dead)


def check_36(g, labels, state):
    # One joint certificate describes all 17 dead rows, despite the
    # many different certificates that have at least one witness.
    certificate = ([(7,22,34), (13,18,22), (12,21,24)],
                   [(30,32,35), (20,32,35), (5,28,33)])
    tests = []
    for c, triples in enumerate(certificate):
        side = state.data[c]
        indices = 0
        for triple in triples:
            q = sum(1 << labels.index(i) for i in triple)
            assert (c, q) in groups(g, 3)
            support = sum(1 << i for i, x in enumerate(state.xs) if (x if c else ~x) & q == q)
            indices |= 1 << side.maximal.index(support)
            tests.append(support)
        assert indices in side.forced
    assert reduce(and_, tests) == state.dead and state.dead.bit_count() == 17


def transition(g, before, x, after):
    # Predict the next graph of compatibility from the old one. Each
    # child vertex is (old row y, color a of its contact with x).
    n = len(g)
    h = before.xs.index(x)
    p, q = (d.partners[h] for d in before.data)
    lost = len(before.xs) - (p | q).bit_count()
    split = (p & q).bit_count()
    assert not before.dead & (p | q)
    lifted = {before.xs[i] | (a << n): (i, a) for a, d in enumerate(before.data)
              for i in bits(d.partners[h])}
    assert sorted(lifted) == after.xs
    assert len(after.xs) == len(before.xs) - lost + split
    pairs = [[t for b, t in groups(g, 2) if b == c] for c in COLORS]
    killed = no_old = no_new = 0
    for j, y in enumerate(after.xs):
        i, a = lifted[y]
        had_old = False
        for c, d in enumerate(before.data):
            expected = 0
            for k, w in enumerate(after.xs):
                l, b = lifted[w]
                if not (d.partners[i] >> l & 1):
                    continue
                had_old = True
                if a == b == c:
                    common = (x & y & w) if c else ~(x | y | w)
                    if any(t & common == t for t in pairs[c]):
                        killed += 1
                        continue
                expected |= 1 << k
            assert expected == after.data[c].partners[j]
        if after.dead >> j & 1:
            if had_old:
                no_new += 1
            else:
                no_old += 1
    return lost, split, killed, no_old, no_new


def slot_audit(g, state, realized):
    # Every intersection of opposite-color supports is an incompatible
    # class. Search for a cover with as many classes as the known extension.
    n, y = state.data
    u = (1 << len(state.xs)) - 1
    classes = [u ^ a for a in minimal(u ^ (r & s) for r in n.maximal for s in y.maximal if r & s)]
    by_row = [[a for a in classes if a >> i & 1] for i in bits(u)]

    def cover(todo, budget):
        if not todo:
            return []
        if not budget:
            return None
        pivot = min(bits(todo), key=lambda i: len(by_row[i]))
        for a in by_row[pivot]:
            rest = cover(todo & ~a, budget-1)
            if rest is not None:
                return [a] + rest
        return None

    chosen = cover(u, 42 - len(g))
    assert chosen is not None and len(chosen) == 42 - len(g)
    occupancy = [sum(s >> i & 1 for s in chosen) for i in bits(u)]
    assert all(occupancy[i] == 1 for i in realized)
    if len(g) == 34:
        print('class occupancy histogram', sorted(Counter(occupancy).items()))
        labels = sorted(set(range(42))-set(CHAIN))
        lookup = [{}, {}]
        for c, q in groups(g, 3):
            s = sum(1 << i for i, x in enumerate(state.xs) if (x if c else ~x) & q == q)
            lookup[c][s] = tuple(labels[j] for j in bits(q))
        for a in chosen:
            r, s = next((r, s) for r in n.maximal for s in y.maximal if r & s == a)
            print('N,Y triangles', lookup[0][r], lookup[1][s], 'support', a.bit_count())
    return occupancy.count(1)


def clique_audit(g, state):
    # Every extension projects to pairwise compatible old rows. A loop
    # would permit repetition and invalidate this simple clique bound.
    graph = [p | q for p, q in zip(*(d.partners for d in state.data))]
    assert all(not (a >> i & 1) for i, a in enumerate(graph))
    target = 42 - len(g)

    def choices(s, k):
        if not k:
            yield ()
            return
        while s.bit_count() >= k:
            b = s & -s
            i = b.bit_length()-1
            s ^= b
            for rest in choices(s & graph[i], k-1):
                yield (i,) + rest

    def complete(indices, h):
        if not indices:
            return True
        i = indices[len(h)-len(g)]
        # Enumerate allowed contact colors to the preceding proposed sites.
        def add_bits(j, row):
            if j == len(h)-len(g):
                yield row
                return
            for c, d in enumerate(state.data):
                if d.partners[i] >> indices[j] & 1:
                    yield from add_bits(j+1, row | c << (len(g)+j))
        for row in add_bits(0, state.xs[i]):
            # Only four-cliques in either neighborhood can cause a new violation.
            child = append(h, row)
            if next(bad_cliques(child, 5), None) is None:
                if len(child) == 42 or complete(indices, child):
                    return True
        return False

    all_rows = (1 << len(graph))-1
    assert next(choices(all_rows, target+1), None) is None
    possible, realized = set(), set()
    candidates = passed = 0
    for group in choices(all_rows, target):
        candidates += 1
        possible.update(group)
        if complete(group, g):
            passed += 1
            realized.update(group)
    assert passed > 0
    singles = slot_audit(g, state, realized)
    return target, candidates, passed, len(possible), len(realized), singles


def suffix_audit(host):
    # All 5! orders above the same 37-site parent. Each subset is one state;
    # an edge appends a particular omitted host label, not an arbitrary row.
    suffix = CHAIN[3:]
    print('order states row-range dead-range steps gains filter-deaths pair-deaths')
    for size in range(len(suffix), -1, -1):
        counts, deaths = [], []
        steps = gains = filters = extra = 0
        for drop in combinations(suffix, size):
            labels = sorted(set(range(42)) - set(drop))
            g = parent(drop)
            before = analyze(g, detail=False)
            counts.append(len(before.xs))
            deaths.append(before.dead.bit_count())
            for new in drop:
                x = sum(1 << j for j, label in enumerate(labels) if label in host[new])
                after = analyze(append(g, x), detail=False)
                lost, split, _, f, e = transition(g, before, x, after)
                steps += 1
                gains += split > lost
                filters += bool(f)
                extra += bool(e)
        print(42-size, len(counts), (min(counts), max(counts)), (min(deaths), max(deaths)),
              steps, gains, filters, extra)


def run():
    host = parent(())
    print('sites rows maximal[N,Y] forced[N,Y] blocked[N,Y] dead (joint,distinct,private,minimum)')
    # Keep original relative order for the first 34. Append in CHAIN order.
    # At 39 this again agrees with increasing original labels.
    labels = sorted(set(range(42)) - set(CHAIN))
    g = parent(CHAIN)
    state = analyze(g)
    changes = []
    limits = []
    for new in CHAIN:
        limits.append((len(g), *clique_audit(g, state)))
        if len(g) == 36:
            check_36(g, labels, state)
        if new == 14:
            fork = g, state
        x = sum(1 << j for j, label in enumerate(labels) if label in host[new])
        child = append(g, x)
        after = analyze(child)
        changes.append((len(g), new, *transition(g, state, x, after)))
        g, state = child, after
        labels.append(new)
    assert all((j in g[i]) == (labels[j] in host[labels[i]]) for i, j in combinations(range(42), 2))
    print('sites clique-bound groups realizable-groups candidate-starts actual-starts single-class-rows')
    for result in limits:
        print(*result)
    print('from add lost split rejected-ordered-links dead-by-filter dead-by-new-pair')
    for change in changes:
        print(*change)
    g, state = fork
    assert state.xs[:2] == [51195767954, 51195767986]
    print('all seven first choices at 39, in row order')
    for i, x in enumerate(state.xs):
        after = analyze(append(g, x))
        print('row', i, 'transition', transition(g, state, x, after))
    suffix_audit(host)


if __name__ == '__main__':
    run()
