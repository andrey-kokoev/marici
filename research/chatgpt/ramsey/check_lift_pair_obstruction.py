"""Local pair obstruction; deletion controls check actual, not just pairwise, extensions."""
from itertools import combinations, product
from check_alternate_lift_capacity import X, roles, edge, bit


def check(base):
    base = tuple(sorted(base))
    pairs = tuple(combinations(base, 2))
    singles = [(sum(1 << i for i in t), edge(*t[:2])) for t in combinations(base, 3)
               if len({edge(*p) for p in combinations(t, 2)}) == 1]
    allowed = sum(1 << i for i in base)
    rows = [r for r in range(allowed + 1) if not (r & ~allowed) and
            not any((r & t) == (t if k else 0) for t, k in singles)]
    edges = [[(1 << i) | (1 << j) for i, j in pairs if edge(i, j) == k] for k in (0, 1)]
    def colors(a, b):
        return [k for k, support in enumerate((~(a | b), a & b))
                if not any((support & e) == e for e in edges[k])]
    # Reflexive candidates deliberately retained: guests need not have different rows.
    later = {a: {b for b in rows if a <= b and colors(a, b)} for a in rows}
    def quartets():
        for a in rows:
            for b in sorted(later[a]):
                common = later[a] & later[b]
                for c in sorted(common):
                    for d in sorted(common & later[c]):
                        yield a, b, c, d
    if base == tuple(X):
        assert next(quartets(), None) is None
        return 'no pair-compatible quartet'
    for q in quartets():
        guests = range(len(q))
        gp = tuple(combinations(guests, 2))
        for choices in product(*(colors(q[i], q[j]) for i, j in gp)):
            links = dict(zip(gp, choices))
            if len(set(choices)) == 1:
                continue
            if any(all(links[p] == k for p in combinations(t, 2)) and
                   any(all(bit(q[i], x) == k for i in t) for x in base)
                   for t in combinations(guests, 3) for k in (0, 1)):
                continue
            return q, choices
    raise AssertionError('no actual quartet after deletion')


if __name__ == '__main__':
    print(check(X))
    for x in X:
        print('without', roles[x], check(set(X) - {x}))
