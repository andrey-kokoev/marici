"""34 -> 35. Miss the original five and minimize disagreements with the
spoke hub. Ignore the hub's own link in the distance: there is no loop
sign to copy. Use the ring domain only as an independent audit."""
from itertools import combinations
from pathlib import Path
from random import Random
import json
from check_spoke_outer_seed_neighbors import build_to_33, local as outer_write
from check_spoke_seed_edge_boundary_write import legal, add55, next_rows, verify


def build_to_34():
    g, S, A = build_to_33()
    row, _ = outer_write(g, A, set(range(5)), (0, 1))
    return add55(g, row), S, A


def local(g, S, A, seed):
    hub, = (v for v in S-A if g[v].isdisjoint(A))
    rows = list(legal(g, set(), seed))
    distance = lambda row: len((row ^ g[hub]) - {hub})
    best = min(map(distance, rows))
    row, = [r for r in rows if distance(r) == best]
    return row, rows, best


def audit():
    g, S, A = build_to_34()
    seed = set(range(5))
    row, rows, best = local(g, S, A, seed)
    V = set(range(len(g)))
    # Identify which single links or pairs distinguish this row after all
    # seed misses. A pair is counted once, with signs fixed by the row.
    unique = lambda q: sum(r.intersection(q) == row.intersection(q) for r in rows) == 1
    assert not any(unique({i}) for i in V-seed)
    assert [q for q in combinations(sorted(V-seed), 2) if unique(q)] == [(24, 25)]
    # No second row with five seed misses, even after intermediate writes.
    for tri, sign in [({5,7,17}, True), ({0,4,10}, False)]:
        assert all((j in g[i]) == sign for i,j in combinations(tri, 2))
        assert all(tri <= r if sign else tri.isdisjoint(r) for r in rows)
    perm = list(range(len(g)))
    Random(3435).shuffle(perm)
    pi = lambda ns: {perm[i] for i in ns}
    moved = [set() for _ in perm]
    for i, ns in enumerate(g):
        moved[perm[i]] = pi(ns)
    assert local(moved, pi(S), pi(A), pi(seed))[0] == pi(row)
    receipt = Path(__file__).with_name('spoke_tip_split_42.json')
    d = json.loads(receipt.read_text())
    out = add55(g, row)
    assert [sorted(i for i in ns if i < j) for j,ns in enumerate(out)] == d['first_contacts_per_row'][:35]
    verify(receipt)
    domain = next_rows(frozenset(d['ordinary_first_distances']), g)
    assert [r for r in domain if r.isdisjoint(seed)] == [row]
    print('legal seed misses', len(rows), 'minimum disagreements', best,
          'ring domain', len(domain), 'row', sorted(row))


if __name__ == '__main__':
    audit()
