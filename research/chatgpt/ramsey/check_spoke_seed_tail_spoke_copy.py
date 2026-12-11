"""35 -> 36: copy the seed tail's spoke on the source, including the
spoke itself. Propagate forced links. Set all remaining links first and
check legality. The audit also tests the weaker eight-link instruction."""
from itertools import combinations
from pathlib import Path
from random import Random
import json
from check_spoke_seed_miss_hub_write import build_to_34, local as hub_write
from check_spoke_seed_edge_boundary_write import legal, cliques, add55, next_rows, verify


def build_to_35():
    g, S, A = build_to_34()
    prev, _, _ = hub_write(g, S, A, set(range(5)))
    return add55(g, prev), S, A


def local(g, S, A, tail):
    spoke, = g[tail] & (S-A)
    on = {spoke} | (g[spoke] & S)
    off = S-on
    V = set(range(len(g)))
    red, blue = (cliques(g, V, 4, b) for b in (True, False))
    while True:
        assert not on & off and all(not q <= on for q in red) and all(not q <= off for q in blue)
        meet = {next(iter(q-off)) for q in blue if len(q-off) == 1} - on
        miss = {next(iter(q-on)) for q in red if len(q-on) == 1} - off
        if not meet and not miss:
            break
        on |= meet
        off |= miss
    free = V-on-off
    row = on | free
    assert all(not q <= row for q in red) and all(row & q for q in blue)
    return row, free


def audit():
    g, S, A = build_to_35()
    seed = set(range(5))
    row, free = local(g, S, A, 0)
    assert free == {15,16,22,23}
    rows = list(legal(g, row & A, A-row))
    assert all(r & S == row & S for r in rows)
    # The only residual condition is to meet 16 or 23. The two fixed
    # misses below complete a second four with them.
    four = {16,23,27,31}
    assert all(j not in g[i] for i,j in combinations(four,2))
    assert all(not r & {27,31} for r in rows)
    choices = {t for k in range(5) for t in combinations(sorted(free),k) if {16,23}.intersection(t)}
    assert {tuple(sorted(r & free)) for r in rows} == choices and all(r <= row for r in rows)
    perm = list(range(len(g)))
    Random(3536).shuffle(perm)
    pi = lambda vs: {perm[i] for i in vs}
    moved = [set() for _ in perm]
    for i, ns in enumerate(g):
        moved[perm[i]] = pi(ns)
    assert local(moved, pi(S), pi(A), perm[0]) == (pi(row), pi(free))
    receipt = Path(__file__).with_name('spoke_tip_split_42.json')
    d = json.loads(receipt.read_text())
    out = add55(g,row)
    assert [sorted(i for i in ns if i < j) for j,ns in enumerate(out)] == d['first_contacts_per_row'][:36]
    verify(receipt)
    domain = next_rows(frozenset(d['ordinary_first_distances']),g)
    assert [r for r in domain if r & A == row & A] == [row]
    singles = {v:(sum(1 for _ in legal(g,{v},seed-{v})),sum(r & seed == {v} for r in domain)) for v in seed}
    print('row', sorted(row), 'remaining', sorted(free), 'legal for eight', len(rows),
          'ring domain', len(domain), 'one seed contact (legal, ring)', singles)


if __name__ == '__main__':
    audit()
