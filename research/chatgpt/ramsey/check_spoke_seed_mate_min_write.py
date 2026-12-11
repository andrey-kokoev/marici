"""26 -> 27: extend the seed edge through the mate of its head. Copy the
mate on the spoke layer. Split the phase-entry pair and take the legal row
with the fewest first contacts. Only the audit uses the receipt or ring."""
from itertools import combinations
from pathlib import Path
from random import Random
import json

from check_spoke_opposite_corner_pair_write import build_to_25, local as previous
from check_spoke_corner_pair_write import add55, cliques, next_rows, verify


def build_to_26():
    g, S, A = build_to_25()
    row, _ = previous(g, S, A, 0, {19, 20}, {22, 23}, 24)
    return add55(g, row), S, A


def local(g, S, A, seed, pair):
    tail, head = seed
    arms = {v for v in A if len(g[v] & A) == 2}
    mate, = g[head] & arms
    assert head in arms and tail in g[head] and tail not in arms
    # On the source, meet the mate, its first neighbors, and the seed tail.
    fixed = {tail, mate} | (S & g[mate])
    V = set(range(len(g)))
    outside = sorted(V - S)
    first, second = (cliques(g, V, 4, b) for b in (True, False))
    legal = []
    for k in range(len(outside) + 1):
        for t in combinations(outside, k):
            row = fixed | set(t)
            if not any(q <= row for q in first) and all(q & row for q in second):
                legal.append(row)
    split = [r for r in legal if len(r & pair) == 1]
    minimum = min(map(len, split))
    row, = [r for r in split if len(r) == minimum]
    return row, legal, split


def audit():
    g, S, A = build_to_26()
    pair = {22, 23}
    row, legal, split = local(g, S, A, (0, 1), pair)
    assert row == set.intersection(*split)
    perm = list(range(len(g)))
    Random(2627).shuffle(perm)
    pi = lambda vs: {perm[i] for i in vs}
    moved = [set() for _ in perm]
    for i, ns in enumerate(g):
        moved[perm[i]] = pi(ns)
    assert local(moved, pi(S), pi(A), (perm[0], perm[1]), pi(pair))[0] == pi(row)

    receipt = Path(__file__).with_name('spoke_tip_split_42.json')
    d = json.loads(receipt.read_text())
    out = add55(g, row)
    assert [sorted(i for i in ns if i < j) for j, ns in enumerate(out)] == d['first_contacts_per_row'][:27]
    verify(receipt)
    domain = next_rows(frozenset(d['ordinary_first_distances']), g)
    assert [r for r in domain if r & A == row & A] == [row]
    print('source', sorted(row & S), 'legal', len(legal), 'split', len(split),
          'optional', sorted(set.union(*split) - row), 'ring domain', len(domain), 'row', sorted(row))


if __name__ == '__main__':
    audit()
