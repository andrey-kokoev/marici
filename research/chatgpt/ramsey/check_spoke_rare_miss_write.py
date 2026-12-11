"""29 -> 30. Meet the eight. Of the spokes that can still be missed,
miss the one with the fewest legal continuations of this one row. Minimize
first contacts outside the source. No future vertex is used by the writer."""
from pathlib import Path
from random import Random
import json
from pysat.solvers import Solver
from check_spoke_seed_entry_spoke_write import build_to_28, local as entry_write
from check_spoke_corner_pair_write import add55, cliques, next_rows, verify


def build_to_29():
    g, S, A = build_to_28()
    row, _, _ = entry_write(g, S, A, set(range(5)), 13, 27)
    return add55(g, row), S, A


def local(g, S, A):
    V = set(range(len(g)))
    red, blue = (cliques(g, V, 4, b) for b in (True, False))
    cnf = [[i + 1] for i in A]
    cnf += [[-i - 1 for i in q] for q in red]
    cnf += [[i + 1 for i in q] for q in blue]
    rows = []
    with Solver(name='cadical195', bootstrap_with=cnf) as sat:
        while sat.solve():
            row = {i - 1 for i in sat.get_model() if i > 0}
            assert A <= row <= V and all(not q <= row for q in red) and all(q & row for q in blue)
            rows.append(row)
            sat.add_clause([(-i - 1 if i in row else i + 1) for i in V])
    counts = {v: sum(v not in r for r in rows) for v in S - A}
    least = min(n for n in counts.values() if n)
    spoke, = [v for v, n in counts.items() if n == least]
    left = [r for r in rows if spoke not in r]
    cost = min(len(r - S) for r in left)
    row, = [r for r in left if len(r - S) == cost]
    return row, counts, left, len(rows)


def audit():
    g, S, A = build_to_29()
    row, counts, left, n = local(g, S, A)
    perm = list(range(len(g)))
    Random(2930).shuffle(perm)
    pi = lambda vs: {perm[i] for i in vs}
    moved = [set() for _ in perm]
    for i, ns in enumerate(g):
        moved[perm[i]] = pi(ns)
    assert local(moved, pi(S), pi(A))[0] == pi(row)
    core = set.intersection(*left)
    assert set.union(*left) - core == {10, 22, 26}
    assert len(left) == 6 and all(r & {10, 26} for r in left)
    receipt = Path(__file__).with_name('spoke_tip_split_42.json')
    d = json.loads(receipt.read_text())
    out = add55(g, row)
    assert [sorted(i for i in ns if i < j) for j, ns in enumerate(out)] == d['first_contacts_per_row'][:30]
    verify(receipt)
    domain = next_rows(frozenset(d['ordinary_first_distances']), g)
    compatible = [r for r in domain if A <= r]
    assert [r for r in compatible if 9 not in r] == [row]
    print('all meet-eight rows', n, 'miss counts', counts, 'common', sorted(core),
          'row', sorted(row), 'ring domain / meet eight', len(domain), len(compatible))


if __name__ == '__main__':
    audit()
