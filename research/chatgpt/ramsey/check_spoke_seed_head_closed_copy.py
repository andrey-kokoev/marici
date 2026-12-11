"""32 -> 33. Close-copy a seed center on the 13-vertex source. Only the
seed head permits a legal row. Propagate the clique constraints and retain
the preceding row's signs on unresolved links. Ring data are audit-only."""
from itertools import combinations
from pathlib import Path
from random import Random
import json
from check_spoke_seed_head_corner_exit import build_to_31, local as exit_write
from check_spoke_seed_edge_boundary_write import legal, cliques, add55, next_rows, verify


def build_to_32():
    g, S, A = build_to_31()
    row, _ = exit_write(g, A, set(range(5)), 1)
    return add55(g, row), S, A


def local(g, S, seed, last):
    V = set(range(len(g)))
    counts = {}
    for center in seed:
        fixed = {center} | (g[center] & S)
        counts[center] = sum(1 for _ in legal(g, fixed, S-fixed))
    center, = [i for i in seed if counts[i]]
    on = {center} | (g[center] & S)
    off = S-on
    red, blue = (cliques(g, V, 4, b) for b in (True, False))
    waves = []
    while True:
        assert not on & off and all(not q <= on for q in red) and all(not q <= off for q in blue)
        meet = {next(iter(q-off)) for q in blue if len(q-off) == 1} - on
        miss = {next(iter(q-on)) for q in red if len(q-on) == 1} - off
        if not meet and not miss:
            break
        waves.append((meet, miss))
        on |= meet
        off |= miss
    free = V-on-off
    assert last not in free
    row = on | (g[last] & free)
    assert all(not q <= row for q in red) and all(q & row for q in blue)
    return row, counts, free, waves


def audit():
    g, S, A = build_to_32()
    seed = set(range(5))
    row, counts, free, waves = local(g, S, seed, 31)
    assert counts[1] == 3 and free == {14,20}
    source = row & S
    assert {frozenset(x & free) for x in legal(g, source, S-source)} == {
        frozenset({14}), frozenset({20}), frozenset({14,20})}
    perm = list(range(len(g)))
    Random(3233).shuffle(perm)
    pi = lambda vs: {perm[i] for i in vs}
    moved = [set() for _ in perm]
    for i, ns in enumerate(g):
        moved[perm[i]] = pi(ns)
    assert local(moved, pi(S), pi(seed), perm[31])[0] == pi(row)

    # Even the weaker footprint on the eight cannot be used twice.
    agree = list(legal(g, row & A, A-row))
    for tri, sign in [({0,1,18}, True), ({2,5,11}, False)]:
        assert all((j in g[i]) == sign for i,j in combinations(tri,2))
        assert all(tri <= x if sign else tri.isdisjoint(x) for x in agree)
    receipt = Path(__file__).with_name('spoke_tip_split_42.json')
    d = json.loads(receipt.read_text())
    out = add55(g,row)
    assert [sorted(i for i in ns if i < j) for j,ns in enumerate(out)] == d['first_contacts_per_row'][:33]
    verify(receipt)
    domain = next_rows(frozenset(d['ordinary_first_distances']),g)
    assert [x for x in domain if x & A == row & A] == [row]
    print('seed centers',counts,'waves',[(sorted(p),sorted(m)) for p,m in waves],
          'eight only',len(agree),'ring domain',len(domain),'row',sorted(row))


if __name__ == '__main__':
    audit()
