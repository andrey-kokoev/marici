"""Dual cover update. The update uses only bounds and antichains of sets."""
from itertools import combinations, product

from check_partner_sets import bounds, covered, maximal, ORDERS, direct, summarize


def extend(profile, core):
    # Level j lists the largest intersections of j cores. Level 0 is {V}.
    return (profile[0],) + tuple(
        maximal(set(old) | {x & core for x in previous})
        for previous, old in zip(profile, profile[1:] + (frozenset(),)))


def project(profile, upper, c):
    # Keep all maximal D satisfying every core constraint simultaneously.
    result = profile[0]
    for j, level in enumerate(profile[1:], 1):
        for core in level:
            choices = [a for a in upper[c, j] if a & core == core]
            result = maximal({x & a for x in result for a in choices})
            if not result:
                return result
    return result


def dual(upper, full, orders):
    child = {}
    for c in (0, 1):
        child[c, 1] = frozenset(a for a in upper[c, 1] if covered(full ^ a, upper[1-c, 1]))
    for c, order in enumerate(orders):
        cores = [full ^ cover for cover in child[1-c, 1]]
        profiles = {(frozenset({full}),)}
        for t in range(1, order - 1):
            next_profiles = set()
            outputs = set()
            for profile in profiles:
                for core in cores:  # reuse is allowed
                    new = extend(profile, core)
                    if new in next_profiles:
                        continue
                    candidates = project(new, upper, c)
                    if candidates:
                        next_profiles.add(new)
                        outputs.update(candidates)
            profiles = next_profiles
            if t == 1:
                assert maximal(outputs) == child[c, 1]
            else:
                child[c, t] = maximal(outputs)
    return child


def cover_update(n, old, p, orders=ORDERS):
    upper = bounds(n, old, p, orders)
    return None if upper is None else dual(upper, (1 << (n+1)) - 1, orders)


def brute(graph, orders):
    # Independent graph test without extra reference restrictions for higher grades.
    n = len(graph)
    full = (1 << n) - 1
    result = {}
    for c, order in enumerate(orders):
        for t in range(1, order - 1):
            hits = set()
            for rows in product(range(1 << n), repeat=t):
                g = graph + tuple(x | (((1 << i)-1) << n if c else 0) for i, x in enumerate(rows))
                if any(all((g[b] >> a) & 1 == d for a, b in combinations(q, 2))
                       for d, k in enumerate(orders) for q in combinations(range(n+t), k)):
                    continue
                common = full
                for x in rows:
                    common &= x if c else ~x
                hits.add(common)
            result[c, t] = maximal(hits)
    return result


def check():
    count = legal = empty = 0
    for graph in [(0, 0, 3), (0, 0, 0, 1, 3), (0, 0, 0, 1, 7),
                  (0, 0, 0, 6, 9, 4, 3), (0, 0, 0, 6, 9, 4, 35)]:
        n = len(graph)
        oracle = direct(graph, n-1)
        old = summarize(n, oracle)
        for p in range(1 << n):
            count += 1
            child = cover_update(n, old, p)
            if not oracle((p,), (0,)):
                assert child is None
                continue
            legal += 1
            assert child == summarize(n+1, direct(graph + (p,), n-1))
            empty += not child[0, 2]
    print(f'[3,4]: {count} proposals, {legal} legal, {empty} legal children with no N pair')
    for orders in [(4, 4), (5, 3)]:
        count = 0
        for edge in (0, 1):
            graph = (0, edge)
            old = brute(graph, orders)
            for p in range(4):
                expected = None if orders == (5, 3) and edge and p == 3 else brute(graph+(p,), orders)
                assert cover_update(2, old, p, orders) == expected
                count += 1
        print(f'{orders}: {count} proposals matched graph tests')
    # An empty old graph followed by one site has just one maximal opposite
    # singleton. Its cover must be reusable to realize grade three.
    orders = (5, 3)
    assert cover_update(0, brute((), orders), 0, orders)[0, 3] == {1}


if __name__ == '__main__':
    check()
