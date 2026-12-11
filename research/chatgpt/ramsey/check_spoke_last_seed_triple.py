"""36 -> 37. Meet exactly three vertices of the original five-cycle.
Reverse the seed tail on the spoke layer; minimize total first contacts.
Test all triples, and certify that no two such rows can coexist."""
from itertools import combinations
from pathlib import Path
from random import Random
import json
from check_spoke_seed_tail_spoke_copy import build_to_35, local as spoke_write
from check_spoke_seed_edge_boundary_write import legal, add55, next_rows, verify


def build_to_36():
    g, S, A = build_to_35()
    prev, _ = spoke_write(g, S, A, 0)
    return add55(g, prev), S, A


def local(g, S, A, seed, tail):
    triples = []
    for q in combinations(sorted(seed), 3):
        on = set(q)
        triples.extend(legal(g, on, seed-on))
    spokes = S-A
    copy = [r for r in triples if r & spokes == spokes-g[tail]]
    minimum = min(map(len, copy))
    row, = [r for r in copy if len(r) == minimum]
    return row, triples, copy


def audit():
    g, S, A = build_to_36()
    seed = set(range(5))
    row, triples, copy = local(g, S, A, seed, 0)
    assert all(r & seed == {0,1,4} for r in triples)
    assert {frozenset(r) for r in copy} == {frozenset(row), frozenset(row|{26})}
    # This certificate applies even if there are intervening writes.
    for tri, sign in [({0,1,17}, True), ({2,8,32}, False)]:
        assert all((b in g[a]) == sign for a,b in combinations(tri,2))
        assert all(tri <= r if sign else tri.isdisjoint(r) for r in triples)
    perm = list(range(len(g)))
    Random(3637).shuffle(perm)
    pi = lambda vs: {perm[i] for i in vs}
    moved = [set() for _ in perm]
    for i, ns in enumerate(g):
        moved[perm[i]] = pi(ns)
    assert local(moved, pi(S), pi(A), pi(seed), perm[0])[0] == pi(row)
    receipt = Path(__file__).with_name('spoke_tip_split_42.json')
    d = json.loads(receipt.read_text())
    out = add55(g,row)
    assert [sorted(i for i in ns if i < j) for j,ns in enumerate(out)] == d['first_contacts_per_row'][:37]
    verify(receipt)
    domain = next_rows(frozenset(d['ordinary_first_distances']),g)
    assert [r for r in domain if len(r & seed) == 3] == [row]
    print('three seed contacts',len(triples),'reverse tail',len(copy),
          'ring domain',len(domain),'row',sorted(row))


if __name__ == '__main__':
    audit()
