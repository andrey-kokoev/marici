"""One rule for orders 38 through 41, with order 37 as a scope control.
No seed, source, stage, or target data in the selector. Count next writes,
not completions to 42. Each legal successor restricts to a legal old row.
"""
from pathlib import Path
from random import Random
import json
from check_spoke_seed_edge_completion import build_to_37, local as edge_write, after
from check_spoke_seed_edge_boundary_write import legal, add55, verify


def rank(g, last):
    rows = list(legal(g, set(), set()))
    pool = [r for r in rows if last in r] or rows
    return [(r, sum(1 for _ in after(g, rows, r))) for r in pool]


def finish(g, last):
    trace = []
    while candidates := rank(g, last):
        best = max(score for _,score in candidates)
        row, = [r for r,score in candidates if score == best]
        trace.append((row, sorted(score for _,score in candidates)))
        last = len(g)
        g = add55(g,row)
    return trace


def audit():
    g, _, _ = build_to_37()
    prev, _ = edge_write(g, set(range(5)), (0,1))
    control = rank(g,36)
    assert max(s for _,s in control) == 27 and (prev,8) in control
    g = add55(g, prev)
    trace = finish(g,37)
    assert [s for _,s in trace] == [[3,5],[1,1,2,2,4],[0,1],[0]]
    perm = list(range(38))
    Random(3839).shuffle(perm)
    moved = [set() for _ in perm]
    perm.extend(range(38,42))
    pi = lambda vs: {perm[i] for i in vs}
    for i,ns in enumerate(g):
        moved[perm[i]] = pi(ns)
    assert finish(moved,perm[37]) == [(pi(r),s) for r,s in trace]
    for r,_ in trace:
        # Cross-check all scores in the pool with fresh legal-row queries.
        for x,s in rank(g,len(g)-1):
            assert s == sum(1 for _ in legal(add55(g,x),set(),set()))
        g = add55(g,r)
    receipt = Path(__file__).with_name('spoke_tip_split_42.json')
    assert [sorted(i for i in ns if i<j) for j,ns in enumerate(g)] == json.loads(receipt.read_text())['first_contacts_per_row']
    verify(receipt)
    print('candidate scores', [s for _,s in trace], 'order 37 control: recorded 8, best 27')


if __name__ == '__main__':
    audit()
