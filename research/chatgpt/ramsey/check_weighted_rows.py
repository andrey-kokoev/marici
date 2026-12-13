"""Joint restrictions on the fixed 113-row obstruction. Requires python-sat."""
from itertools import combinations
from pathlib import Path
from pysat.solvers import Solver
from check_catalogue_bound import cliques, rejection_depth
from check_continuation import append, groups, rows
from search_slot_bound import Parent, host_graph, bits
from check_slot_coloring import adjacency


def load(p):
    data = Path(__file__).with_name('pair_obstruction_22.txt')
    pairs = [tuple(map(int, line.split())) for line in data.read_text().splitlines()]
    xs, weights = map(list, zip(*pairs))
    assert len(set(xs)) == len(xs) == 113 and sum(weights) == 21195840
    assert set(xs) <= set(rows(p.g)) and min(weights) > 0
    return xs, weights


def independent(graph, weights, pool):
    best = (0, ())
    def visit(pool, total, chosen):
        nonlocal best
        best = max(best, (total, chosen))
        left = sum(weights[i] for i in bits(pool))
        while pool and total + left > best[0]:
            b = pool & -pool
            i = b.bit_length()-1
            pool ^= b
            left -= weights[i]
            visit(pool & ~graph[i], total+weights[i], chosen+(i,))
    visit(pool, 0, ())
    return best


def singles(p, xs, weights):
    m = len(xs)
    g = adjacency(p, xs+p.anchors)
    pool = sum(1 << i for i in range(m) if not g[i] >> i & 1)
    results = []
    for j, a in enumerate(p.anchors):
        value, q = independent(g, weights, pool & ~g[m+j])
        assert not any(g[i] >> h & 1 for i in (*q, m+j) for h in (*q, m+j))
        results.append((value, p.omitted[j], [xs[i] for i in q]))
    print('range', min(results)[0], max(results))


def expand(p, xs, weights):
    for i, mask in enumerate(adjacency(p, xs)):
        if mask >> i & 1:
            # All mutual edges must be N, and a common N edge excludes three.
            x = xs[i]
            assert any(x & t == t for t in p.triangles[1])
            assert any(not c and not x & t for c, t in groups(p.g, 2))
            xs.append(x)
            weights.append(weights[i])
    return [mask & ~(1 << i) for i, mask in enumerate(adjacency(p, xs))]


def partition(p, xs):
    # Give both copies of the repeatable row to the same class.
    m = len(xs)
    r = xs.index(xs[-1])
    all_x = xs + p.anchors
    g = [v & ~(1 << i) for i, v in enumerate(adjacency(p, all_x))]
    for a, b in combinations(range(m, len(g)), 2):
        initial = sum(1 << i for i in (a, b, r, m-1))
        if any(rejection_depth(p, all_x, q) is None for q in cliques(g, initial, 3)):
            continue
        with Solver(name='cadical195') as s:
            single = [j for j in range(m, len(g)) if j not in (a, b)]
            for i in range(m-1):
                s.add_clause([1+i] + [1+i+k*m for k, j in enumerate(single, 1)
                                       if not g[j] >> i & 1 and i != r])
            for k, j in enumerate(single, 1):
                free = ((1 << (m-1))-1) & ~g[j]
                for i in bits(free):
                    for h in bits(g[i] & free & ((1 << i)-1)):
                        s.add_clause([-(1+i+k*m), -(1+h+k*m)])
            while s.solve():
                on = set(s.get_model())
                block = initial | sum(1 << i for i in range(m-1) if i+1 in on)
                bad = [q for q in cliques(g, block, 3) if rejection_depth(p, all_x, q) is None]
                if bad:
                    for q in bad:
                        s.add_clause([-(1+i) for i in q if not initial >> i & 1])
                    continue
                left = ((1 << m)-1) & ~block
                parts = []
                for k, j in enumerate(single, 1):
                    part = sum(1 << i for i in bits(left) if i+1+k*m in on and not g[j] >> i & 1)
                    assert all(not g[i] & part for i in bits(part))
                    left ^= part
                    parts.append(part.bit_count())
                assert not left
                print('cover', p.omitted[a-m], p.omitted[b-m], [xs[i] for i in bits(block) if i<m-1], parts)
                return
    print('no single double class')


def audit():
    p = Parent(host_graph(0), 22)
    xs, weights = load(p)
    singles(p, xs, weights)
    simple = [a & ~(1 << i) for i, a in enumerate(adjacency(p, xs))]
    pool = (1 << len(xs))-1
    assert next(cliques(simple, pool, 16), None) is not None
    assert next(cliques(simple, pool, 17), None) is None
    triples = [rejection_depth(p, xs, q) for q in cliques(simple, pool, 3)]
    print('compatible triples', len(triples), 'impossible', triples.count(3))
    expand(p, xs, weights)
    assert len(xs) == 114 and xs[-1] == 2349434
    partition(p, xs)


if __name__ == '__main__':
    audit()
