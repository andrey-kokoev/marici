"""uv run --with python-sat python check_triangle_basis.py

Check a certificate from the parent constraints, not a list of legal rows.
All triangles use the original labels of host 0. SAT variables start at 1.
"""
from itertools import combinations
from pysat.solvers import Solver
from check_continuation import append, groups, parent
from check_diagonal_double_twice import bad_cliques

DROP = (14, 15, 17)
OLD = [i for i in range(42) if i not in DROP]
N, Y = 0, 1
BASIS = {N: [(0, 2, 8), (2, 8, 12)],
         Y: [(1, 11, 34), (5, 28, 36), (6, 19, 26)]}


def labels(q):
    return tuple(j for i, j in enumerate(OLD) if q >> i & 1)


def literals(c, q):
    return [(OLD.index(j) + 1) * (1 if c else -1) for j in q]


def extends(x, c, q):
    return all((x >> OLD.index(j)) & 1 == c for j in q)


def requirements(g):
    # Each old four-clique must receive the other color at least once.
    return [literals(1-c, labels(q)) for c, q in groups(g, 4)]


def maximal_supports(clauses, triangles, c):
    # Process the triangles in old-label order. A row in support(t) but
    # not support(b) must miss at least one required entry of b.
    maximal = []
    with Solver(name='cadical195', bootstrap_with=clauses) as s:
        def implies(t, b):
            assumptions = literals(c, t)
            return all(not s.solve(assumptions=assumptions + [-lit])
                       for lit in literals(c, b) if lit not in assumptions)

        for t in sorted(triangles):
            if any(implies(t, b) for b in maximal):
                continue
            maximal = [b for b in maximal if not implies(b, t)]
            maximal.append(t)
    return maximal


def check_basis(g, clauses, c):
    triangles = [labels(q) for b, q in groups(g, 3) if b == c]
    basis = BASIS[c]
    assert all(t in triangles for t in basis)
    maximal = maximal_supports(clauses, triangles, c)
    print('discovered representatives:', maximal)
    # The named triangles in the explanation can differ from the first
    # encountered representatives. Recheck domination independently.
    assert len(maximal) == len(basis)
    with Solver(name='cadical195', bootstrap_with=clauses) as s:
        for t in triangles:
            given = literals(c, t)
            assert any(all(not s.solve(assumptions=given + [-lit])
                           for lit in literals(c, b)) for b in basis), t

    def witness(flags):
        with Solver(name='cadical195', bootstrap_with=clauses) as w:
            for t, flag in zip(basis, flags, strict=True):
                if flag == '1':
                    for lit in literals(c, t):
                        w.add_clause([lit])
                else:
                    w.add_clause(literals(1-c, t))
            assert w.solve()
            return sum(1 << (i-1) for i in w.get_model() if i > 0)

    # Each blocked pair needs a different triangle: their sets of
    # common witnesses are disjoint. Repeated old rows are allowed.
    tests = [('10', '10'), ('01', '01')] if c == N else [
        ('100', '100'), ('110', '011'), ('101', '011')]
    used = set()
    for a, b in tests:
        x, y = witness(a), witness(b)
        shared = {t for t in triangles if extends(x, c, t) and extends(y, c, t)}
        assert shared and not shared & used
        used |= shared
    print('NY'[c], len(triangles), 'triangles; minimum basis size', len(basis))
    # The only needed universal alternatives: D or E; A or B; A or C.
    for t in basis[1:]:
        with Solver(name='cadical195', bootstrap_with=clauses) as s:
            for b in (basis[0], t):
                s.add_clause(literals(1-c, b))
            assert not s.solve()
    # Both sides of the resulting partner test are attainable.
    for flags in ('10', '01') if c == N else ('100', '011'):
        witness(flags)


def check_flip(g, clauses):
    x = 51195767954
    z = x ^ (1 << OLD.index(5))
    assert not extends(x, Y, (5,)) and z == 51195767986
    def signature(w, c):
        return [int(extends(w, c, t)) for t in BASIS[c]]
    for w in (x, z):
        assert next(bad_cliques(append(g, w), 5), None) is None
        print(w, 'N', signature(w, N), 'Y', signature(w, Y))
    for c in (N, Y):
        def link(w):
            return {labels(q) for b, q in groups(g, 3) if b == c and extends(w, c, labels(q))}
        before, after = link(x), link(z)
        print('NY'[c], len(before), '->', len(after))
        # Direct check of the small certificate, independent of domination.
        with Solver(name='cadical195', bootstrap_with=clauses) as s:
            for t in BASIS[c][:2]:
                assert t in after
                s.add_clause(literals(1-c, t))
            assert not s.solve()
    # First row x still permits two further sites. Check the actual graph.
    h = append(g, x)
    h = append(h, 100107126883 | (1 << 39))
    h = append(h, 221790821480 | (1 << 39))  # Y to x, N to the other new site
    assert next(bad_cliques(h, 5), None) is None
    print('verified 42-site witness and 40-site dead end')


if __name__ == '__main__':
    graph = parent(DROP)
    cnf = requirements(graph)
    print(len(cnf), 'old four-clique constraints')
    for color in (N, Y):
        check_basis(graph, cnf, color)
    check_flip(graph, cnf)
