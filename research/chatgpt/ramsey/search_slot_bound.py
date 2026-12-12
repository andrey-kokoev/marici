"""Search for a sharp [5,5] cover on a restriction of a known 42-site host.
Run with uv run --with python-sat python search_slot_bound.py.

A sharp cover has one slot per omitted host vertex: the omitted rows
coexist so no two can occupy the same slot. For each slot require one
triangle of each color extended by its host row. A second SAT query finds
an uncovered legal row, if any. Use it to constrain the next proposal.
"""
from itertools import combinations, count
from pathlib import Path
from pysat.solvers import Solver
from check_diagonal_double_twice import bad_cliques
from check_continuation import groups
from check_support_growth import CHAIN, bits

DATA = Path(__file__).resolve().parents[2] / 'grothendieck/r55_42some.g6'
ORDER = tuple(i for i in range(37) if i not in CHAIN) + CHAIN
COLORS = (0, 1)


def host_graph(index):
    line = DATA.read_text().splitlines()[index]
    assert ord(line[0]) == 105
    g = [set() for _ in range(42)]
    for j in range(42):
        for i in range(j):
            k = j*(j-1)//2 + i
            if (ord(line[1+k//6])-63) & (32 >> (k%6)):
                g[i].add(j)
                g[j].add(i)
    assert next(bad_cliques(g, 5), None) is None
    return g


def forbid(c, t):
    return [(-1 if c else 1)*(i+1) for i in bits(t)]


def model_row(s, n):
    return sum(1 << (i-1) for i in s.get_model() if 0 < i <= n)


class Parent:
    def __init__(self, host, n, order=ORDER):
        assert sorted(order) == list(range(42)) and 0 < n < 42
        self.old = order[:n]
        self.n = n
        self.omitted = order[n:]
        self.g = [{i for i, u in enumerate(self.old) if u in host[v]} for v in self.old]
        self.anchors = [sum(1 << i for i, u in enumerate(self.old) if u in host[v])
                        for v in self.omitted]
        self.boundary = [forbid(c, q) for c, q in groups(self.g, 4)]
        self.triangles = [[], []]
        for c, q in groups(self.g, 3):
            self.triangles[c].append(q)

    def repeat(self):
        for c in COLORS:
            with Solver(name='cadical195', bootstrap_with=self.boundary) as s:
                for t in self.triangles[c]:
                    s.add_clause(forbid(c, t))
                if s.solve():
                    return c, model_row(s, self.n)
        return None

    def uncovered(self, slots):
        with Solver(name='cadical195', bootstrap_with=self.boundary) as s:
            for t, u in slots:
                s.add_clause(forbid(0, t) + forbid(1, u))
            return model_row(s, self.n) if s.solve() else None

    def search(self, limit=300):
        ids = count(1)
        tests = []
        sample = []
        with Solver(name='cadical195') as choose:
            for x in self.anchors:
                # A selected triangle forces its three membership bits.
                # Extra bits are harmless; only one true triangle is read.
                flags = [next(ids) for _ in self.old]
                options = []
                for c in COLORS:
                    pool = {}
                    for t in self.triangles[c]:
                        if t & (x if c else ~x) == t:
                            v = next(ids)
                            pool[v] = t
                            for i in bits(t):
                                choose.add_clause([-v, flags[i]])
                    choose.add_clause(list(pool))
                    options.append(pool)
                tests.append((flags, options))
            for _ in range(limit):
                if not choose.solve():
                    return 'impossible', sample, None
                on = set(choose.get_model())
                slots = [tuple(next(t for v, t in pool.items() if v in on) for pool in opts)
                         for _, opts in tests]
                y = self.uncovered(slots)
                if y is None:
                    return 'cover', sample, slots
                assert y not in sample
                sample.append(y)
                hits = []
                for x, (flags, _) in zip(self.anchors, tests):
                    h = next(ids)
                    hits.append(h)
                    for i in bits(x ^ y):
                        choose.add_clause([-h, -flags[i]])
                choose.add_clause(hits)
        return 'unknown', sample, None


if __name__ == '__main__':
    host = host_graph(0)
    for n in range(34, 27, -1):
        p = Parent(host, n)
        result, sample, slots = p.search(1200)
        print(n, result, len(sample), flush=True)
        if n == 29 and slots:
            for label, slot in zip(p.omitted, slots):
                print(label, [tuple(p.old[i] for i in bits(t)) for t in slot])
    for n in range(28, 16, -1):
        print(n, 'repeat witness (color, row)', Parent(host, n).repeat())
