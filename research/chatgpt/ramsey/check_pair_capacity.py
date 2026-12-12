"""Exact [3,3] capacities on the selected 22-site parent.
Run with uv run --with python-sat python check_pair_capacity.py.
"""
from collections import Counter
from contextlib import ExitStack
from itertools import combinations, permutations
from pysat.solvers import Solver
from check_continuation import append, groups
from search_slot_bound import Parent, bits, host_graph


def classes(p):
    edges = list(groups(p.g, 2))
    for c, y in edges:
        if c:
            for d, n in edges:
                if not d and not y & n:
                    yield y, n, [j for j, x in enumerate(p.anchors) if x & (y | n) == y]


def templates(k):
    # All sites must meet the same two pairs. Thus permutations are safe,
    # but exchanging colors is not. Each template stores only the Y edges.
    edges = list(combinations(range(k), 2))
    seen = set()
    for mask in range(1 << len(edges)):
        t = frozenset(edges[i] for i in bits(mask))
        if t in seen or any(len({e in t for e in combinations(q, 2)}) == 1
                            for q in combinations(range(k), 3)):
            continue
        yield t
        for perm in permutations(range(k)):
            seen.add(frozenset(tuple(sorted((perm[i], perm[j]))) for i, j in t))


def constraints(p, k, t):
    for i in range(k):
        for clause in p.boundary:
            yield [v + (p.n*i if v > 0 else -p.n*i) for v in clause]
        for j in range(i):
            c = int((j, i) in t)
            for tri in p.triangles[c]:
                yield [(1-2*c)*(1+p.n*h+v) for h in (i, j) for v in bits(tri)]
    # No monochromatic triple among new sites, so these clauses suffice.
    # Do not impose row distinctness: a legal row can occur more than once.


def possible(p, solvers, k, y, n):
    fixed = [(1+p.n*i+v)*(1 if y >> v & 1 else -1)
             for i in range(k) for v in bits(y | n)]
    for t, s in solvers[k]:
        if not s.solve(assumptions=fixed):
            continue
        on = set(s.get_model())
        g = p.g
        for i in range(k):
            x = sum(1 << v for v in range(p.n) if 1+p.n*i+v in on)
            assert x & (y | n) == y
            g = append(g, x | sum(1 << (p.n+j) for j in range(i) if (j, i) in t))
        assert not list(groups(g, 5))
        return True
    return False


def capacities(p):
    with ExitStack() as stack:
        solvers = {k: [(t, stack.enter_context(Solver(name='cadical195',
                       bootstrap_with=constraints(p, k, t)))) for t in templates(k)]
                   for k in range(1, 6)}
        assert [len(solvers[k]) for k in range(1, 6)] == [1, 2, 2, 3, 1]
        for y, n, a in classes(p):
            # The known host gives the lower bound. R(3,3)=6 gives the upper.
            assert len(a) <= 5
            k = 5
            while k > len(a) and not possible(p, solvers, k, y, n):
                k -= 1
            yield y, n, a, k


if __name__ == '__main__':
    totals = Counter((len(a), k) for _, _, a, k in capacities(Parent(host_graph(0), 22)))
    print('host occupancy / exact capacity', sum(totals.values()))
    for count in range(5):
        print(count, [totals[count, k] for k in range(6)])
