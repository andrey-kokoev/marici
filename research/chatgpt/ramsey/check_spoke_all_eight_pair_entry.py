"""29 -> 30. When all meet-eight candidates miss a common second triangle,
only two more meet-eight vertices can coexist. Start the pair by maximizing
legal meet-eight successors, then unrestricted successors. No spoke pins.
"""
from itertools import combinations
from pathlib import Path
import json
from check_spoke_rare_miss_write import build_to_29
from check_spoke_seed_edge_boundary_write import legal, cliques, add55, verify
from check_spoke_second_all_eight_copy import select as second_write


def rank(g,A):
    V = set(range(len(g)))
    rows = list(legal(g,A,set()))
    missed = V - set.union(*rows)
    assert cliques(g,missed,3,False) and cliques(g,A,2,True)
    # The mutual link must be first. Two rows may meet iff their common
    # first neighbors contain no first triangle. Index row sets by bitsets.
    mask = lambda q: sum(1<<i for i in q)
    masks = [mask(r) for r in rows]
    blocks = []
    for q in cliques(g,V,3,True):
        t = mask(q)
        blocks.append((t,sum(1<<j for j,s in enumerate(masks) if t&s == t)))
    counts = []
    for s in masks:
        bad = 0
        for t,indices in blocks:
            if t&s == t:
                bad |= indices
        counts.append(len(rows)-bad.bit_count())
    top = max(counts)
    finalists = [r for r,c in zip(rows,counts) if c==top]
    scores = [(r,sum(1 for _ in legal(add55(g,r),set(),set()))) for r in finalists]
    best = max(s for _,s in scores)
    chosen, = [r for r,s in scores if s==best]
    return chosen, scores, top, counts


def audit():
    g,S,A = build_to_29()
    # At order 28 three meet-eight rows coexist: first two miss each other,
    # third meets both. Verify the witness, not just pairwise compatibility.
    h = [r-{28} for r in g[:28]]
    old = list(legal(h,A,set()))
    assert set(range(28))-set.union(*old)=={23,25}
    for extra in [{8,9,10,11,12,13,14,15,17,18,19,21},
                  {8,9,10,11,12,17,21,22,27},
                  {8,9,10,11,12,16,20,26,28,29}]:
        r = A|extra
        assert next(legal(h,r,set(range(len(h)))-r),None)==r
        h = add55(h,r)
    row, scores, top, counts = rank(g,A)
    assert (len(counts),counts.count(0),top)==(889,624,192)
    assert sorted(s for _,s in scores)==[18055,18790,24241]
    pools = [{frozenset(x) for x in legal(add55(g,r),A,set())} for r,_ in scores]
    assert len(pools[0])==top and all(p==pools[0] for p in pools)
    h = add55(g,row)
    r,_,_,_ = second_write(h,A)
    out = add55(h,r)
    receipt = Path(__file__).with_name('spoke_tip_split_42.json')
    assert [sorted(i for i in ns if i<j) for j,ns in enumerate(out)]==json.loads(receipt.read_text())['first_contacts_per_row'][:31]
    verify(receipt)
    print('meet-eight finalists: (spokes, unrestricted successors)',
          sorted((sorted(r & (S-A)),s) for r,s in scores))


if __name__=='__main__':
    audit()
