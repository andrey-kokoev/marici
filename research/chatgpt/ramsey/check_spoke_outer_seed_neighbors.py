"""33 -> 34. Use the two other neighbors of a seed edge in the seed
five-cycle. On the eight meet the union of their open first neighborhoods.
Unit deductions suffice for the marked edge; compare all other seed edges
and all smaller pin sets on the eight separately from the ring control."""
from itertools import combinations
from pathlib import Path
from random import Random
import json
from pysat.solvers import Solver
from check_spoke_seed_head_closed_copy import build_to_32, local as head_write
from check_spoke_seed_edge_boundary_write import legal, cliques, add55, next_rows, verify


def build_to_33():
    g, S, A = build_to_32()
    row, _, _, _ = head_write(g, S, set(range(5)), 31)
    return add55(g, row), S, A


def footprint(g, A, seed, edge):
    a, b = edge
    assert b in g[a] and {a, b} <= seed <= A
    c, = (seed & g[a]) - {b}
    d, = (seed & g[b]) - {a}
    return A & (g[c] | g[d])


def local(g, A, seed, edge):
    V = set(range(len(g)))
    on = footprint(g, A, seed, edge)
    off = A-on
    red, blue = (cliques(g, V, 4, sign) for sign in (True, False))
    waves = []
    while on | off != V:
        meet = {next(iter(q-off)) for q in blue if len(q-off) == 1} - on
        miss = {next(iter(q-on)) for q in red if len(q-on) == 1} - off
        assert meet or miss, 'unit deductions stopped before closure'
        on |= meet
        off |= miss
        assert on.isdisjoint(off)
        waves.append((meet,miss))
    assert all(not q <= on for q in red) and all(q & on for q in blue)
    return on, waves


def minimum_pins(g, A, row):
    # Exclude the selected row. A pin set determines it iff this second-row
    # query is unsatisfiable. Only test pin signs that match the legal row.
    V = set(range(len(g)))
    red, blue = (cliques(g, V, 4, sign) for sign in (True, False))
    clauses = [[-i-1 for i in q] for q in red] + [[i+1 for i in q] for q in blue]
    sign = lambda i: i+1 if i in row else -i-1
    clauses.append([-sign(i) for i in V])
    with Solver(name='cadical195', bootstrap_with=clauses) as sat:
        for k in range(len(A)+1):
            pins = [q for q in combinations(sorted(A), k) if not sat.solve(assumptions=list(map(sign,q)))]
            if pins:
                return pins
    raise AssertionError('footprint is not unique')


def audit():
    g, _, A = build_to_33()
    seed = set(range(5))
    row, waves = local(g,A,seed,(0,1))
    counts = {}
    for edge in combinations(sorted(seed),2):
        if edge[1] in g[edge[0]]:
            take = footprint(g,A,seed,edge)
            counts[edge] = sum(1 for _ in legal(g,take,A-take))
    assert counts[(0,1)] == sum(counts.values()) == 1
    pins = minimum_pins(g,A,row)
    perm = list(range(len(g)))
    Random(3334).shuffle(perm)
    pi = lambda vs: {perm[i] for i in vs}
    moved = [set() for _ in perm]
    for i, ns in enumerate(g):
        moved[perm[i]] = pi(ns)
    assert local(moved,pi(A),pi(seed),(perm[0],perm[1]))[0] == pi(row)
    receipt = Path(__file__).with_name('spoke_tip_split_42.json')
    d = json.loads(receipt.read_text())
    out = add55(g,row)
    assert [sorted(i for i in ns if i < j) for j,ns in enumerate(out)] == d['first_contacts_per_row'][:34]
    verify(receipt)
    domain = next_rows(frozenset(d['ordinary_first_distances']),g)
    assert [r for r in domain if r & A == row & A] == [row]
    print('row', sorted(row), 'deduction rounds', len(waves), 'seed edges', counts,
          'minimum pin sets', pins, 'ring domain',len(domain))


if __name__ == '__main__':
    audit()
