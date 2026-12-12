"""Exact [5,5] lookahead on a fixed 39-site parent. Python 3.10+, no solver."""
from itertools import combinations, product
from pathlib import Path
from check_diagonal_double_twice import bad_cliques


def parent(drop):
    line = (Path(__file__).resolve().parents[2] / 'grothendieck/r55_42some.g6').read_text().splitlines()[0]
    assert ord(line[0]) == 105
    old = [i for i in range(42) if i not in drop]
    g = [set() for _ in old]
    for i, j in combinations(range(len(old)), 2):
        k = old[j] * (old[j] - 1) // 2 + old[i]
        if (ord(line[1 + k // 6]) - 63) & (32 >> (k % 6)):
            g[i].add(j)
            g[j].add(i)
    assert next(bad_cliques(g, 5), None) is None
    return g


def append(g, x):
    new = {i for i in range(len(g)) if x >> i & 1}
    return [r | ({len(g)} if i in new else set()) for i, r in enumerate(g)] + [new]


def groups(g, k):
    for q in bad_cliques(g, k):
        yield int(q[1] in g[q[0]]), sum(1 << i for i in q)


def rows(g):
    # Each old four-clique requires one opposite entry. Branch on a
    # frequent unassigned position after all forced entries are applied.
    all_sites = (1 << len(g)) - 1
    def visit(assigned, pending):
        while True:
            rest, forced = [], [0, 0]
            for c, q in pending:
                if q & assigned[1-c]:
                    continue
                q &= ~assigned[c]
                if not q:
                    return
                if q & (q-1):
                    rest.append((c, q))
                else:
                    forced[1-c] |= q
            if forced[0] & forced[1]:
                return
            pending = rest
            if not any(forced):
                break
            assigned = [assigned[c] | forced[c] for c in (0, 1)]
        free = all_sites ^ (assigned[0] | assigned[1])
        if not free:
            yield assigned[1]
            return
        scores = [0] * len(g)
        for _, q in pending:
            while q:
                b = q & -q
                scores[b.bit_length()-1] += 1
                q ^= b
        bit = 1 << scores.index(max(scores)) if pending else free & -free
        yield from visit([assigned[0] | bit, assigned[1]], pending)
        yield from visit([assigned[0], assigned[1] | bit], pending)
    return sorted(visit([0, 0], list(groups(g, 4))))


def audit(drop):
    g = parent(drop)
    xs = rows(g)
    tri = list(groups(g, 3))
    links = [[{q for b, q in tri if b == c and (x if c else ~x) & q == q}
              for c in (0, 1)] for x in xs]
    # For each triangle, store a bit mask of rows that complete it.
    index = {}
    for i, sig in enumerate(links):
        for group in sig:
            for q in group:
                index[q] = index.get(q, 0) | (1 << i)
    pairs = {}
    for i, sig in enumerate(links):
        for c, group in enumerate(sig):
            blocked = 0
            for q in group:
                blocked |= index[q]
            for j in range(len(xs)):
                if not blocked >> j & 1:
                    pairs.setdefault((i, j), []).append(c)
    print('dropped', drop, 'rows in ascending mask order; Y=1')
    for i, x in enumerate(xs):
        child = append(g, x)
        actual = rows(child)
        predicted = sorted(xs[j] | (c << len(g)) for (a, j), cs in pairs.items() if a == i for c in cs)
        assert actual == predicted
        print(i, x, [(j, 'NY'[c]) for (a, j), cs in pairs.items() if a == i for c in cs])
    # Test all ordered triples, including repetitions. If their three
    # mutual bits agree, a common old pair of that color can still block.
    attempts = accepted = 0
    starts = set()
    old_pairs = list(groups(g, 2))
    for i, j, k in product(range(len(xs)), repeat=3):
        for a, b, c in product(pairs.get((i,j), ()), pairs.get((i,k), ()), pairs.get((j,k), ())):
            attempts += 1
            common = xs[i] & xs[j] & xs[k] if a else ~(xs[i] | xs[j] | xs[k])
            ok = not (a == b == c and any(t == a and common & q == q for t, q in old_pairs))
            h = append(append(append(g, xs[i]), xs[j] | a << len(g)), xs[k] | (b + 2*c) << len(g))
            assert ok == (next(bad_cliques(h, 5), None) is None)
            if ok:
                starts.add(i)
                accepted += 1
    print('pairwise triples', attempts, 'legal', accepted, 'possible starts', sorted(starts))
    # Four additions would require a pairwise compatible four-tuple.
    assert not any(all((i, j) in pairs for i, j in combinations(q, 2))
                   for q in product(range(len(xs)), repeat=4))
    print('exact extension heights after the first row:',
          [2 if i in starts else int(any(a == i for a, _ in pairs)) for i in range(len(xs))])


def pairwise_failure():
    # The same old row can occur more than once. Two old sites and all
    # new sites form one Y clique. Two additions pass, three do not.
    g = [{1}, {0}]
    assert 3 in rows(g)
    child = append(g, 3)
    assert 7 in rows(child)
    assert 15 not in rows(append(child, 7))


if __name__ == '__main__':
    pairwise_failure()
    audit((14, 15, 17))
    audit((1, 7, 40))
