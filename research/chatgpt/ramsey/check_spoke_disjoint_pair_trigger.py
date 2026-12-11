"""A persistent start signal for the overlap rule. A pair covers the legal
rows if every row meets an endpoint. Detect two disjoint covers on the
marked eight. Restriction of a later row stays legal on an earlier prefix,
so covers cannot disappear. Check the transition and alternative writes."""
from itertools import combinations
from pathlib import Path
import json
from check_spoke_seed_tail_spoke_copy import build_to_35, local as spoke_write
from check_spoke_final_overlap_rule import finish
from check_spoke_seed_edge_completion import after
from check_spoke_seed_edge_boundary_write import legal, add55, verify


def covers(A, rows):
    return [frozenset(p) for p in combinations(sorted(A), 2)
            if all(r.intersection(p) for r in rows)]


def triggered(A, rows):
    return bool(rows) and any(p.isdisjoint(q) for p,q in combinations(covers(A,rows),2))


def audit():
    g, S, A = build_to_35()
    r, _ = spoke_write(g,S,A,0)
    rows = list(legal(g,set(),set()))
    before = covers(A,rows)
    assert set(before) == set(map(frozenset, [(4,5),(5,6),(5,7)]))
    assert not triggered(A,rows)
    # Every candidate that misses both endpoints of either new cover has
    # the same two triangle obstructions to coexisting with vertex 35.
    bad = [x for x in rows if x.isdisjoint({1,6})]
    assert set(map(frozenset,bad)) == {frozenset(x) for x in rows if x.isdisjoint({3,6})}
    assert len(bad) == 18
    for tri,sign in [({4,8,26},True),({1,3,6},False)]:
        assert all((j in g[i]) == sign for i,j in combinations(tri,2))
        assert all(tri <= x if sign else tri.isdisjoint(x) for x in [r,*bad])
    h = add55(g,r)
    new = list(legal(h,set(),set()))
    assert set(covers(A,new))-set(before) == {frozenset({1,6}),frozenset({3,6})}
    assert triggered(A,new)
    alternatives = sum(triggered(A,list(after(g,rows,x))) for x in rows)
    trace = finish(h,A,35)
    for x,_ in trace:
        assert triggered(A,list(legal(h,set(),set())))
        h = add55(h,x)
    receipt = Path(__file__).with_name('spoke_tip_split_42.json')
    assert [sorted(i for i in ns if i<j) for j,ns in enumerate(h)] == json.loads(receipt.read_text())['first_contacts_per_row']
    verify(receipt)
    print('orders 35/36: legal rows',len(rows),len(new),'blocked',len(bad),
          'triggering writes',alternatives,'of',len(rows),'subsequent overlap writes',len(trace))


if __name__ == '__main__':
    audit()
