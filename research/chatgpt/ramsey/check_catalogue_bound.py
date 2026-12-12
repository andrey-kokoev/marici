"""Check an upper bound on extensions of 328 particular [5,5] parents.
Run with uv run --with python-sat python check_catalogue_bound.py.
"""
from collections import Counter
from itertools import combinations, product
from check_slot_coloring import adjacency
from check_continuation import rows
from search_slot_bound import COLORS, DATA, Parent, host_graph, bits


def cliques(graph, candidates, k):
    """Exact k-cliques. Greedy independent classes bound each prefix."""
    if not k:
        yield ()
        return
    if candidates.bit_count() < k:
        return
    order = []
    pool = candidates
    color = 0
    while pool:
        color += 1
        free = pool
        while free:
            b = free & -free
            i = b.bit_length()-1
            pool ^= b
            free = (free ^ b) & ~graph[i]
            if color >= k:
                order.append(i)
    for i in reversed(order):
        candidates ^= 1 << i
        for rest in cliques(graph, candidates & graph[i], k-1):
            yield (i,) + rest


def rejection_depth(p, xs, indices):
    """Return None if the rows coexist, else the largest required test size."""
    # The common old sites and the proposed sites must not contain a
    # monochromatic five-clique. Try all colors of each undetermined pair.
    pairs = list(combinations(indices, 2))
    choices = []
    for i, j in pairs:
        options = []
        for c in COLORS:
            common = xs[i] & xs[j] if c else ~(xs[i] | xs[j])
            if not any(common & q == q for q in p.triangles[c]):
                options.append(c)
        assert options
        choices.append(options)
    depth = 0
    for colors in product(*choices):
        edge = dict(zip(pairs, colors))
        for k in (3, 4, 5):
            if violates(p, xs, indices, edge, k):
                depth = max(depth, k)
                break
        else:
            return None
    return depth


def obstruction(p, xs, indices):
    depth = rejection_depth(p, xs, indices)
    if depth is None:
        raise AssertionError(('possible 43-site construction', indices))
    return depth


def violates(p, xs, indices, edge, k):
    for q in combinations(indices, k):
        c = edge[q[:2]]
        if any(edge[e] != c for e in combinations(q, 2)):
            continue
        common = (1 << p.n)-1
        for i in q:
            common &= xs[i] if c else ~xs[i]
        if k == 5 or (k == 4 and common):
            return True
        if k == 3 and any((i in p.g[j]) == c for i, j in combinations(bits(common), 2)):
            return True
    return False


def exceptions(p):
    xs = rows(p.g)
    graph = adjacency(p, xs)
    assert all(not (a >> i & 1) for i, a in enumerate(graph)), 'repetitions require a different test'
    counts = Counter()
    for q in cliques(graph, (1 << len(xs))-1, 43-p.n):
        counts[obstruction(p, xs, q)] += 1
    return len(xs), dict(counts)


def audit(n):
    result = Counter()
    for index in range(len(DATA.read_text().splitlines())):
        p = Parent(host_graph(index), n)
        status, sample, slots = p.search(500)
        result[status] += 1
        if slots is None:
            print(index, status, 'sample', len(sample), 'rows and exclusions', exceptions(p), flush=True)
    print('order', n, result)


if __name__ == '__main__':
    audit(32)
