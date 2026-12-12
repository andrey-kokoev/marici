"""Direct certificate for the 34-site parent. No enumeration of legal rows.
Run: uv run --with python-sat python check_eight_slots.py
"""
from itertools import combinations
from pysat.solvers import Solver
from check_continuation import parent, groups
from check_diagonal_double_twice import bad_cliques

# Original zero-based site labels. Each class fixes three N and three Y.
# Key: the one remaining host site in the class. Not required for the upper bound.
SLOTS = {
    37: ((9, 10, 34), (4, 23, 35)),
    38: ((12, 23, 31), (11, 19, 20)),
    39: ((0, 2, 34), (30, 32, 35)),
    40: ((13, 22, 24), (5, 28, 33)),
    41: ((0, 2, 34), (20, 32, 35)),
    14: ((0, 21, 29), (30, 32, 35)),
    15: ((0, 7, 29), (20, 32, 35)),
    17: ((4, 12, 20), (19, 25, 26)),
}


def check():
    host = parent(())
    old = sorted(set(range(42)) - SLOTS.keys())
    g = parent(SLOTS)
    assert len(g) == 34 and next(bad_cliques(host, 5), None) is None
    clauses = [[(-1 if c else 1)*(i+1) for i in range(34) if q >> i & 1]
               for c, q in groups(g, 4)]
    print('legal-row constraints:', len(clauses))
    with Solver(name='cadical195', bootstrap_with=clauses) as s:
        for label, pair in SLOTS.items():
            miss = []
            for c, triple in enumerate(pair):
                assert len(set(triple)) == 3
                assert all((j in host[i]) == c for i, j in combinations(triple, 2))
                miss.extend((-1 if c else 1)*(old.index(i)+1) for i in triple)
            # Miss this slot iff at least one required bit has the wrong color.
            s.add_clause(miss)
            matches = [v for v in SLOTS if all((i in host[v]) == c
                       for c, triple in enumerate(pair) for i in triple)]
            assert matches == [label]
        assert not s.solve(), 'uncovered legal row'
    print('eight classes cover all legal rows; host 0 realizes all eight together')


if __name__ == '__main__':
    check()
