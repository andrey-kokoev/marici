"""28 -> 29: meet the seed and the entry pivot's spoke, including its
neighbors on the eight. Propagate four-clique constraints. Reverse the
previous row only on the contacts still free. No ring data in the write."""
from itertools import combinations
from pathlib import Path
from random import Random
import json

from check_spoke_seed_neighbor_overlap import build_to_27, local as neighbor_write
from check_spoke_corner_pair_write import add55, cliques, next_rows, verify


def build_to_28():
    g, S, A = build_to_27()
    row, _ = neighbor_write(g, S, set(range(5)), (0, 1), 26)
    return add55(g, row), S, A


def local(g, S, A, seed, entry, last):
    V = set(range(len(g)))
    spoke, = g[entry] & (S - A)
    on = seed | {spoke} | (g[spoke] & A)
    off = S - on
    red, blue = (cliques(g, V, 4, sign) for sign in (True, False))
    waves = []
    while True:
        assert on.isdisjoint(off) and all(not q <= on for q in red) and all(not q <= off for q in blue)
        meet = {next(iter(q-off)) for q in blue if len(q-off) == 1} - on
        miss = {next(iter(q-on)) for q in red if len(q-on) == 1} - off
        if not meet and not miss:
            break
        waves.append((meet, miss))
        on |= meet
        off |= miss
    free = V - on - off
    assert last not in free
    row = on | (free - g[last])
    assert all(not q <= row for q in red) and all(q & row for q in blue)
    return row, free, waves


def audit():
    g, S, A = build_to_28()
    seed = set(range(5))
    row, free, waves = local(g, S, A, seed, 13, 27)
    perm = list(range(len(g)))
    Random(2829).shuffle(perm)
    pi = lambda ns: {perm[i] for i in ns}
    moved = [set() for _ in perm]
    for i, ns in enumerate(g):
        moved[perm[i]] = pi(ns)
    assert local(moved, pi(S), pi(A), pi(seed), perm[13], perm[27])[0] == pi(row)

    # All choices of free signs are legal; the reversal is a tie-break.
    V = set(range(len(g)))
    red, blue = (cliques(g, V, 4, sign) for sign in (True, False))
    for k in range(len(free) + 1):
        for t in combinations(free, k):
            candidate = (row-free) | set(t)
            assert all(not q <= candidate for q in red) and all(q & candidate for q in blue)
    receipt = Path(__file__).with_name('spoke_tip_split_42.json')
    d = json.loads(receipt.read_text())
    out = add55(g, row)
    assert [sorted(i for i in ns if i < j) for j, ns in enumerate(out)] == d['first_contacts_per_row'][:29]
    verify(receipt)
    domain = next_rows(frozenset(d['ordinary_first_distances']), g)
    assert [r for r in domain if r & S == row & S] == [row]
    print('waves', [(sorted(p), sorted(m)) for p, m in waves], 'free', sorted(free),
          'ring domain', len(domain), 'row', sorted(row))


if __name__ == '__main__':
    audit()
