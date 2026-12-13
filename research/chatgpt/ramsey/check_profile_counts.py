"""Residual counting rules and a shared decision diagram for minimal tests."""
from functools import cache
from itertools import product
from math import comb

from check_profile_future import blockers, bounds, brute, covered, initial, step


def rules(full, upper, c, limit):
    return reduce_rules((0, f, j) for j in range(1, limit+1) for f in blockers(full, upper[c, j]))


def reduce_rules(items):
    items = {(d, f & ~d if j else 0, j) for d, f, j in items}
    return frozenset((d, f, j) for d, f, j in items if not any(
        (e, g, i) != (d, f, j) and e & d == e and g & (d | f) == g and i <= j
        for e, g, i in items))


def advance(state, core, left):
    # Ignore the new occurrence, or use it in the witnessing group.
    return reduce_rules([(d, f, j) for d, f, j in state if j <= left] +
                        [(d | (f & ~core), f & core, j-1) for d, f, j in state if 0 < j <= left+1])


def diagram(n, cores, limit, state):
    """Node 0 rejects, 1 accepts. Other nodes have sorted (value, child) arcs."""
    nodes = [(), ()]
    unique = {}

    @cache
    def build(pos, left, bad, smaller):
        if not bad or (0, 0, 0) in smaller or bad <= smaller:
            return 0
        if pos == n + len(cores):
            return int((0, 0, 0) in bad)
        arcs = []
        if pos < n:
            bit = 1 << pos
            # Demand coordinates precede core coordinates. A zero bit must
            # still be supplied by every core in the witnessing group.
            def demand(s):
                return reduce_rules((d & ~bit, f & ~bit, j) for d, f, j in s)
            choices = [(bad, smaller, left), (demand(bad), reduce_rules(demand(smaller) | bad), left)]
        else:
            core = cores[pos-n]
            choices = [(bad, smaller, left)]
            for k in range(1, left+1):
                prev, prev_small, _ = choices[-1]
                # Deleting any one of k equal copies gives k-1 copies.
                choices.append((advance(prev, core, left-k),
                                reduce_rules(advance(prev_small, core, left-k) |
                                             {(d, f, j) for d, f, j in prev if j <= left-k}), left-k))
        for value, (fail, sub, budget) in enumerate(choices):
            child = build(pos+1, budget, fail, sub)
            if child:
                arcs.append((value, child))
        if not arcs:
            return 0
        key = (pos, tuple(arcs))
        if key not in unique:
            unique[key] = len(nodes)
            nodes.append(key[1])
        return unique[key]

    root = build(0, limit, state, frozenset())
    return root, nodes


def expand(n, root, nodes):
    # Only used for small independent comparisons.
    def paths(node):
        if node == 1:
            yield ()
        for value, child in nodes[node]:
            for tail in paths(child):
                yield (value,) + tail
    return frozenset((sum(x << i for i, x in enumerate(path[:n])), path[n:]) for path in paths(root))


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
                    assert expand(3, *diagram(3, cores, left, state)) == expected
                    if not left:
                        return 1
                    return 1 + sum(walk(advance(state, k, left-1), step(expected, i, left-1), left-1)
                                   for i, k in enumerate(cores))
                total += walk(rules(7, upper, c, limit), initial(7, upper, c, limit, cores), limit)
    print(f'{total} histories: every minimal pair matched')
    for n in (6, 12, 20):
        # [n,n], only N edge 01, T=n-2. See profile_counts.md.
        cores = [3] + [1 << i for i in range(2, n)]
        root, nodes = diagram(n, cores, n-2, frozenset({(0, 3, n-2)}))
        sizes = [0, 1]
        for arcs in nodes[2:]:
            sizes.append(sum(sizes[child] for _, child in arcs))
        assert sizes[root] == comb(2*n-4, n-2)
        print(f'n={n}: {sizes[root]} minimal pairs, {len(nodes)-2} nonterminal nodes')


if __name__ == '__main__':
    check()
