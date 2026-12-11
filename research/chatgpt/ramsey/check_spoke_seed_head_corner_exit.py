"""31 -> 32. On the eight, miss the seed head's first neighbors and
its only corner outside the seed five. Take the legal row with the most
first contacts. The two-miss control tests whether this choice follows
from keeping as many contacts on the eight as possible (it does not)."""
from itertools import combinations
from pathlib import Path
from random import Random
import json
from check_spoke_seed_edge_boundary_write import (
    build_to_30, local as boundary_write, legal, add55, next_rows, verify,
)


def build_to_31():
    g, S, A = build_to_30()
    prev, _, _ = boundary_write(g, S, A, (0, 1), {21, 22})
    return add55(g, prev), S, A


def local(g, A, seed, head):
    corners = {v for v in A if len(g[v] & A) == 3}
    corner, = corners - seed
    miss = (A & g[head]) | {corner}
    rows = list(legal(g, A - miss, miss))
    best = max(map(len, rows))
    row, = [r for r in rows if len(r) == best]
    return row, rows


def audit():
    g, _, A = build_to_31()
    seed = set(range(5))
    row, rows = local(g, A, seed, 1)
    assert len(rows) == 2 and set.union(*rows) - set.intersection(*rows) == {15}
    perm = list(range(len(g)))
    Random(3132).shuffle(perm)
    pi = lambda vs: {perm[i] for i in vs}
    moved = [set() for _ in perm]
    for i, ns in enumerate(g):
        moved[perm[i]] = pi(ns)
    assert local(moved, pi(A), pi(seed), perm[1])[0] == pi(row)

    # Exhaust all masks with at most two misses, not just ring embeddings.
    near = {}
    for k in range(3):
        for mask in combinations(sorted(A), k):
            miss = set(mask)
            count = sum(1 for _ in legal(g, A-miss, miss))
            if count:
                near[mask] = count
    assert near == {(0,4): 8, (2,3): 20}
    receipt = Path(__file__).with_name('spoke_tip_split_42.json')
    d = json.loads(receipt.read_text())
    out = add55(g, row)
    assert [sorted(i for i in ns if i < j) for j, ns in enumerate(out)] == d['first_contacts_per_row'][:32]
    verify(receipt)
    domain = next_rows(frozenset(d['ordinary_first_distances']), g)
    assert [r for r in domain if r & A == row & A] == [row]
    ring_near = {m: sum(A-r == set(m) for r in domain) for m in near}
    print('at most two misses: local', near, 'ring', ring_near, 'ring domain', len(domain), 'row', sorted(row))


if __name__ == '__main__':
    audit()
