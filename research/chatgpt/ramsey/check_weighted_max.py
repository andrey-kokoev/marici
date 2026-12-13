"""Maximize simultaneous site count and weight on the fixed obstruction."""
from itertools import combinations
from pysat.solvers import Solver
from check_weighted_rows import load, expand, Parent, host_graph, bits, append, groups


def maximum(p, xs, graph, weights, legal):
    n = len(xs)
    forced = [[0]*n for _ in range(2)]
    for i in range(n):
        for j in bits(graph[i]):
            for c, common in enumerate((~(xs[i]|xs[j]), xs[i]&xs[j])):
                if any(t & common == t for t in p.triangles[c]):
                    forced[1-c][i] |= 1 << j
    edges = list(groups(p.g, 2))
    def forbidden(q, c):
        common = (1 << p.n)-1
        for i in q:
            common &= xs[i] if c else ~xs[i]
        if len(q) == 3:
            return any(d == c and common & t == t for d, t in edges)
        return len(q) == 5 or bool(common)

    def var(i, j):
        return 1 + min(i, j)*n + max(i, j)

    def feasible(q):
        # Local edge variables. Learn only obstructions encountered in models.
        with Solver(name='cadical195') as s:
            for i, j in combinations(q, 2):
                for c in (0, 1):
                    if forced[c][i] >> j & 1:
                        s.add_clause([(2*c-1)*var(i, j)])
            while s.solve():
                yes = set(s.get_model())
                g = p.g
                for h, i in enumerate(q):
                    g = append(g, xs[i] | sum(1 << (p.n+r) for r, j in enumerate(q[:h])
                                              if var(i, j) in yes))
                bad = False
                for c, mask in groups(g, 5):
                    t = [q[i] for i in bits(mask >> p.n)]
                    assert len(t) >= 3
                    s.add_clause([(1-2*c)*var(i, j) for i, j in combinations(t, 2)])
                    bad = True
                if not bad:
                    return True
        return False

    # Precompute forbidden triples with all edges forced. Additional
    # restrictions are checked only for candidates that improve the record.
    stop = [[0]*n for _ in range(n)]
    if legal:
        for c, adj in enumerate(forced):
            for i in range(n):
                for j in bits(adj[i] & ((1 << i)-1)):
                    for h in bits(adj[i] & adj[j] & ((1 << j)-1)):
                        if forbidden((i, j, h), c):
                            for a, b, d in [(i,j,h), (j,h,i), (h,i,j)]:
                                stop[a][b] |= 1 << d
                                stop[b][a] |= 1 << d
    best = (0, ())
    def visit(pool, q, value):
        nonlocal best
        if value > best[0]:
            if legal and not feasible(q):
                return
            best = value, q
        order = []
        rest, bound = pool, value
        while rest:
            free, high = rest, 0
            while free:
                bit = free & -free
                i = bit.bit_length()-1
                rest ^= bit
                free = (free ^ bit) & ~graph[i]
                high = max(high, weights[i])
                order.append((i, bound+high))
            bound += high
        for i, upper in reversed(order):
            if upper <= best[0]:
                return
            pool ^= 1 << i
            child = pool & graph[i]
            for j in q:
                child &= ~stop[i][j]
            visit(child, q+(i,), value+weights[i])
    visit((1 << n)-1, (), 0)
    return best


if __name__ == '__main__':
    p = Parent(host_graph(0), 22)
    xs, weights = load(p)
    graph = expand(p, xs, weights)
    for legal in (False, True):
        for w in ([1]*len(xs), weights):
            score, q = maximum(p, xs, graph, w, legal)
            print('legal' if legal else 'pairwise', score, [xs[i] for i in q], flush=True)
