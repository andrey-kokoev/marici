"""Select the last four rows on the recorded path from the current graph,
marked seed, and most recent vertex. Check the receipt only after selection."""
from pathlib import Path
from random import Random
import json
from check_spoke_seed_edge_completion import build_to_37, local as edge_write, after, profile
from check_spoke_seed_edge_boundary_write import legal, add55, verify


def finish(g, seed, last):
    trace = []
    for step in range(4):
        rows = list(legal(g, set(), set()))
        if step == 0:
            choices = [r for r in rows if last in r]
            biggest = max(map(len, choices))
            row, = [r for r in choices if len(r) == biggest]
        elif step == 1:
            row, = [r for r in rows if r & seed == g[last] & seed]
        elif step == 2:
            row, = [r for r in rows if len(r & seed) == 1]
        else:
            row, = rows
        trace.append((row, len(rows)))
        last = len(g)
        g = add55(g, row)
    assert not list(legal(g, set(), set()))
    return trace


def audit():
    g, _, _ = build_to_37()
    seed = set(range(5))
    prev, _ = edge_write(g, seed, (0,1))
    g = add55(g, prev)
    trace = finish(g, seed, 37)
    rows = list(legal(g, set(), set()))
    meet = [r for r in rows if 37 in r]
    chosen = trace[0][0]
    other, = [r for r in meet if r != chosen]
    assert chosen-other == {3} and other <= chosen
    assert max(profile(add55(g,other), list(after(g,rows,other)))) == 41
    perm = list(range(38))
    Random(3842).shuffle(perm)
    moved = [set() for _ in perm]
    perm.extend(range(38,42))
    pi = lambda vs: {perm[i] for i in vs}
    for i,ns in enumerate(g):
        moved[perm[i]] = pi(ns)
    assert finish(moved, pi(seed), perm[37]) == [(pi(r),n) for r,n in trace]
    receipt = Path(__file__).with_name('spoke_tip_split_42.json')
    data = json.loads(receipt.read_text())
    for row, _ in trace:
        g = add55(g,row)
    assert [sorted(i for i in ns if i<j) for j,ns in enumerate(g)] == data['first_contacts_per_row']
    verify(receipt)
    print('legal row counts', [n for _,n in trace], 'seed contacts', [sorted(r & seed) for r,_ in trace])


if __name__ == '__main__':
    audit()
