"""Test one stage-independent selector on the suffix from order 36.
Prefer meeting the most recent vertex, then retain as many of its first
contacts on the eight as possible, then maximize legal immediate successors.
"""
from pathlib import Path
from random import Random
import json
from check_spoke_last_seed_triple import build_to_36
from check_spoke_seed_tail_spoke_copy import build_to_35
from check_spoke_seed_edge_completion import after
from check_spoke_seed_edge_boundary_write import legal, add55, verify


def rank(g, A, last):
    rows = list(legal(g, set(), set()))
    if not rows:
        return [], []
    eligible = [r for r in rows if last in r] or rows
    overlap = lambda r: len(r & g[last] & A)
    best = max(map(overlap, eligible))
    pool = [r for r in eligible if overlap(r) == best]
    scores = [(r, sum(1 for _ in after(g,rows,r))) for r in pool]
    return scores, [len(rows), len(eligible), best, sorted(v for _,v in scores)]


def finish(g, A, last):
    trace = []
    while True:
        scores, stats = rank(g, A, last)
        if not scores:
            return trace
        top = max(v for _,v in scores)
        row, = [r for r,v in scores if v == top]
        trace.append((row,stats))
        last = len(g)
        g = add55(g,row)


def audit():
    g, _, A = build_to_36()
    trace = finish(g,A,35)
    perm = list(range(36))
    Random(3642).shuffle(perm)
    moved = [set() for _ in perm]
    perm.extend(range(36,36+len(trace)))
    pi = lambda vs: {perm[i] for i in vs}
    for i,ns in enumerate(g):
        moved[perm[i]] = pi(ns)
    assert finish(moved,pi(A),perm[35]) == [(pi(r),stats) for r,stats in trace]
    for row,_ in trace:
        g = add55(g,row)
    receipt = Path(__file__).with_name('spoke_tip_split_42.json')
    d = json.loads(receipt.read_text())
    assert [sorted(i for i in ns if i<j) for j,ns in enumerate(g)] == d['first_contacts_per_row']
    verify(receipt)
    h,_,A = build_to_35()
    scores, stats = rank(h,A,34)
    actual = set(d['first_contacts_per_row'][35])
    assert 34 in actual and len(actual & h[34] & A) == 1 and stats[2] == 3
    print('order: legal, eligible, best overlap, successor counts')
    for n,(_,stats) in enumerate(trace,36):
        print(n,stats)


if __name__ == '__main__':
    audit()
