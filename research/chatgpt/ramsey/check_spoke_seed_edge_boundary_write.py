"""30 -> 31. Meet the eight and the spokes of the original seed edge.
Meet both vertices at the [4,5]/[5,5] boundary, then minimize additional
first contacts. Separately certify a sharp two-vertex bound for meeting
all eight over the order-29 prefix. No ring data in either result."""
from pathlib import Path
from random import Random
import json
from pysat.solvers import Solver
from check_spoke_rare_miss_write import build_to_29, local as rare_write
from check_spoke_corner_pair_write import add55, cliques, next_rows, verify


def legal(g, on, off):
    V = set(range(len(g)))
    red, blue = (cliques(g, V, 4, sign) for sign in (True, False))
    cnf = [[i+1] for i in on] + [[-i-1] for i in off]
    cnf.extend([-i-1 for i in q] for q in red)
    cnf.extend([i+1 for i in q] for q in blue)
    with Solver(name='cadical195', bootstrap_with=cnf) as sat:
        while sat.solve():
            row = {i-1 for i in sat.get_model() if i > 0}
            yield row
            sat.add_clause([-i-1 if i in row else i+1 for i in V])


def build_to_30():
    g, S, A = build_to_29()
    row, _, _, _ = rare_write(g, S, A)
    return add55(g, row), S, A


def local(g, S, A, seed_edge, boundary):
    a, b = seed_edge
    assert a in g[b] and {a,b} <= A and boundary.isdisjoint(S)
    source = A | ((S-A) & (g[a] | g[b]))
    rows = list(legal(g, source, S-source))
    keep = [r for r in rows if boundary <= r]
    best = min(map(len, keep))
    row, = [r for r in keep if len(r) == best]
    return row, rows, keep


def audit():
    g, S, A = build_to_30()
    row, rows, keep = local(g, S, A, (0,1), {21,22})
    all_eight = list(legal(g, A, set()))
    assert all(29 in r for r in all_eight)
    perm = list(range(len(g)))
    Random(3031).shuffle(perm)
    pi = lambda vs: {perm[i] for i in vs}
    moved = [set() for _ in perm]
    for i, ns in enumerate(g):
        moved[perm[i]] = pi(ns)
    assert local(moved, pi(S), pi(A), (perm[0],perm[1]), pi({21,22}))[0] == pi(row)

    # Bound on all extensions of the order-29 parent, not just this row.
    parent = [ns-{29} for ns in g[:-1]]
    tri = {13,23,25}
    assert all(tri.isdisjoint(parent[i]) for i in tri)
    assert not any(tri & r for r in legal(parent, A, set()))
    # Two new all-eight rows must meet (else second five with tri).
    # Three would give a first five with the seed edge.
    assert 1 in parent[0] and {0,1} <= A
    out = add55(g, row)
    assert all(A <= out[i] for i in (29,30)) and 29 in out[30]
    assert not list(legal(out, A, set()))

    receipt = Path(__file__).with_name('spoke_tip_split_42.json')
    d = json.loads(receipt.read_text())
    assert [sorted(i for i in ns if i < j) for j, ns in enumerate(out)] == d['first_contacts_per_row'][:31]
    verify(receipt)
    domain = next_rows(frozenset(d['ordinary_first_distances']), g)
    assert [r for r in domain if A <= r] == [row]
    print('meet eight / source / boundary', len(all_eight), len(rows), len(keep),
          'boundary extras', [sorted(r-row) for r in keep], 'row', sorted(row),
          'ring domain', len(domain))


if __name__ == '__main__':
    audit()
