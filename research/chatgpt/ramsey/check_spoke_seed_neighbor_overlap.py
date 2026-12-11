"""27 -> 28: copy the other seed neighbor of the tail on the source.
Minimize common first contacts with the preceding row. The receipt and
ring family enter only in the independent checks after the local write."""
from itertools import combinations
from pathlib import Path
from random import Random
import json

from check_spoke_seed_mate_min_write import build_to_26, local as mate_write
from check_spoke_corner_pair_write import add55, cliques, next_rows, verify


def build_to_27():
    g, S, A = build_to_26()
    row, _, _ = mate_write(g, S, A, (0, 1), {22, 23})
    return add55(g, row), S, A


def local(g, S, seed, edge, last):
    tail, head = edge
    assert seed <= S and head in seed & g[tail] and tail in seed
    corner, = (seed & g[tail]) - {head}
    fixed = {corner} | (S & g[corner])
    V = set(range(len(g)))
    outside = sorted(V - S)
    red, blue = (cliques(g, V, 4, b) for b in (True, False))
    legal = []
    for k in range(len(outside) + 1):
        for t in combinations(outside, k):
            row = fixed | set(t)
            if all(not q <= row for q in red) and all(q & row for q in blue):
                legal.append(row)
    score = lambda row: len(row & g[last])
    best = min(map(score, legal))
    row, = [r for r in legal if score(r) == best]
    return row, legal


def audit():
    g, S, A = build_to_27()
    seed = set(range(5))
    row, legal = local(g, S, seed, (0, 1), 26)
    perm = list(range(len(g)))
    Random(2728).shuffle(perm)
    pi = lambda vs: {perm[i] for i in vs}
    moved = [set() for _ in perm]
    for i, ns in enumerate(g):
        moved[perm[i]] = pi(ns)
    assert local(moved, pi(S), pi(seed), (perm[0], perm[1]), perm[26])[0] == pi(row)

    receipt = Path(__file__).with_name('spoke_tip_split_42.json')
    d = json.loads(receipt.read_text())
    out = add55(g, row)
    assert [sorted(i for i in ns if i < j) for j, ns in enumerate(out)] == d['first_contacts_per_row'][:28]
    verify(receipt)
    domain = next_rows(frozenset(d['ordinary_first_distances']), g)
    assert [r for r in domain if r & A == row & A] == [row]
    common = set.intersection(*legal)
    print('source', sorted(row & S), 'common later', sorted(common - S),
          'alternatives and overlap', [(sorted(r-common), len(r & g[26])) for r in legal],
          'ring domain', len(domain), 'row', sorted(row))


if __name__ == '__main__':
    audit()
