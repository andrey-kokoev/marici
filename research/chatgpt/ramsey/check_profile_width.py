"""Ordered minimal failure diagrams. Coordinates: demand bits, then core counts by ID."""
from functools import cache
from itertools import product
from math import comb, prod

from check_profile_counts import advance, rules
from check_profile_future import bounds, brute, covered, initial, step


def incidence(n, cores, state):
    # One term uses its count coordinate and the labels missing from that core.
    return tuple((a, j, tuple((1 << (n+i), f & ~k) for i, k in enumerate(cores)) if j else ())
                 for a, f, j in sorted(state))


def cut_cost(terms, past):
    def factor(a, j, edges):
        scope = a
        weight = 1
        for count, missing in edges:
            edge = count | missing
            scope |= edge
            if edge & past and edge & ~past:
                weight *= j+1 if count & past else 2
        if not scope & past or not scope & ~past:
            return 1
        return 1 + (j+1)*weight
    return prod(factor(*rule) for rule in terms)


def best_order(size, terms):
    return minimax(size, lambda mask: cut_cost(terms, mask))


def exact_order(size, paths):
    # Small-instance oracle only: one suffix language per distinct live node.
    def width(mask):
        groups = {}
        for path in paths:
            prefix = tuple(x for i, x in enumerate(path) if mask >> i & 1)
            suffix = tuple(x for i, x in enumerate(path) if not (mask >> i & 1))
            groups.setdefault(prefix, set()).add(suffix)
        return len({frozenset(group) for group in groups.values()})
    return minimax(size, width)


def minimax(size, cut):
    @cache
    def solve(mask):
        if not mask:
            return 1, ()
        cost = cut(mask)
        options = []
        for i in range(size):
            if mask >> i & 1:
                peak, order = solve(mask ^ (1 << i))
                options.append((max(peak, cost), order+(i,)))
        return min(options)
    return solve((1 << size)-1)


def update(rule, past, bit, value, record):
    # None means a mandatory demand failed. Pending -1 means eligible so far
    # but count unread. Zero means blocked or zero count.
    a, j, edges = rule
    if record is None or (a & bit and not value):
        return None
    total, pending = record
    old = iter(pending)
    new = []
    for count, missing in edges:
        scope = count | missing
        if not scope & ~past:
            continue
        x = next(old) if scope & past else -1
        if missing & bit and not value:
            x = 0
        if count & bit and x:
            x = min(value, j)
        if not scope & ~(past | bit):
            total = min(j, total+x)
        elif scope & (past | bit):
            new.append(x)
    return total, tuple(new)


def diagram(n, cores, limit, state, order):
    terms = incidence(n, cores, state)
    assert sorted(order) == list(range(n+len(cores)))
    nodes = [(), ()]
    ids = {}
    widths = [0]*len(order)
    visits = [0]*(len(order)+1)

    @cache
    def build(pos, past, left, records):
        visits[pos] += 1
        if not any(b is not None for b, _ in records):
            return 0
        if pos == len(order):
            hits = [(j, b, s) for (_, j, _), (b, s) in zip(terms, records)]
            return int(any((j, ()) == b for j, b, _ in hits) and
                       not any((j, ()) in s for j, _, s in hits))
        i = order[pos]
        bit = 1 << i
        arcs = []
        for v in range(2 if i < n else left+1):
            child = []
            for rule, (b, smaller) in zip(terms, records):
                sub = {update(rule, past, bit, v, x) for x in smaller}
                if v:
                    sub.add(update(rule, past, bit, v-1, b))
                sub.discard(None)
                child.append((update(rule, past, bit, v, b), frozenset(sub)))
            target = build(pos+1, past | bit, left if i < n else left-v, tuple(child))
            if target:
                arcs.append((v, target))
        if not arcs:
            return 0
        key = pos, tuple(arcs)
        if key not in ids:
            ids[key] = len(nodes)
            nodes.append(key[1])
            widths[pos] += 1
        return ids[key]
    root = build(0, 0, limit, tuple(((0, ()), frozenset()) for _ in terms))
    return root, nodes, widths, visits


def check_paths(n, order, expected, result):
    root, nodes, _, _ = result
    sizes = [0, 1]
    for arcs in nodes[2:]:
        sizes.append(sum(sizes[t] for _, t in arcs))
    assert sizes[root] == len(expected)
    for d, m in expected:
        values = tuple(d >> i & 1 for i in range(n)) + m
        node = root
        for i in order:
            node = dict(nodes[node])[values[i]]
        assert node == 1


def check():
    total = 0
    for orders in [(4, 4), (5, 3), (6, 3)]:
        for edge in (0, 1):
            old = brute((0, edge), orders)
            for p, c in product(range(4), range(2)):
                upper = bounds(2, old, p, orders)
                if upper is None:
                    continue
                cores = sorted(7 ^ a for a in upper[1-c, 1] if covered(7 ^ a, upper[c, 1]))
                limit = orders[c]-2
                def walk(state, expected, left):
                    size = 3 + len(cores)
                    _, best = best_order(size, incidence(3, cores, state))
                    for order in (tuple(range(size)), tuple(reversed(range(size))), best):
                        check_paths(3, order, expected, diagram(3, cores, left, state, order))
                    if not left:
                        return 1
                    return 1 + sum(walk(advance(state, k, left-1), step(expected, i, left-1), left-1)
                                   for i, k in enumerate(cores))
                total += walk(rules(7, upper, c, limit), initial(7, upper, c, limit, cores), limit)
    print(f'{total} histories: all minimal pairs matched in three orders')
    for n in (4, 6, 8):
        full = (1 << n)-1
        cores = [full ^ (1 << i) for i in range(n)]
        state = {(0, full, n)}
        paired = tuple(x for i in range(n) for x in (i, i+n))
        if n <= 6:
            peak, _ = best_order(2*n, incidence(n, cores, state))
            assert peak == 1+2*(n+1)
        for order in (tuple(range(2*n)), paired):
            root, nodes, widths, visits = diagram(n, cores, n, state, order)
            sizes = [0, 1]
            for arcs in nodes[2:]:
                sizes.append(sum(sizes[t] for _, t in arcs))
            assert sizes[root] == comb(2*n-1, n)
            if order != paired:
                assert widths[n] == (1 << n)-1
            print(n, 'paired' if order == paired else 'split', sum(widths), max(widths), sum(visits))


    # Crown graph, horizon n. The two whole-side cores come first in grouped order.
    for n in (3, 4, 5, 6):
        a = (1 << n)-1
        b = a << n
        full = a | b
        cores = [a, b] + [full ^ ((1 << i) | (1 << (n+i))) for i in range(n)]
        state = {(0, a, n), (0, b, n)}
        grouped = (2*n, 2*n+1) + tuple(x for i in range(n) for x in (i, i+n, 2*n+2+i))
        if n == 3:
            size = 3*n+2
            upper = {(0, j): {full} for j in range(1, n)}
            upper[0, n] = {full ^ (1 << i) ^ (1 << (n+k)) for i, k in product(range(n), repeat=2)}
            pairs = initial(full, upper, 0, n, cores)
            paths = [tuple(d >> i & 1 for i in range(2*n)) + m for d, m in pairs]
            peak, exact = exact_order(size, paths)
            _, proxy = best_order(size, incidence(2*n, cores, state))
            for label, order in [('proxy', proxy), ('exact', exact)]:
                result = diagram(2*n, cores, n, state, order)
                check_paths(2*n, order, pairs, result)
                print(label, n, order, max(result[2]))
            assert max(result[2]) == peak
        for order in (tuple(range(3*n+2)), grouped):
            root, nodes, widths, visits = diagram(2*n, cores, n, state, order)
            sizes = [0, 1]
            for arcs in nodes[2:]:
                sizes.append(sum(sizes[t] for _, t in arcs))
            assert sizes[root] == 2*comb(2*n+1, n)-2
            if order != grouped:
                assert widths[n] >= (1 << n)-1
            print('crown', n, 'grouped' if order == grouped else 'split', sum(widths), max(widths), sum(visits))


if __name__ == '__main__':
    check()
