"""28 -> 29. Meet the seed with as few source contacts as possible. Keep
room for two later meet-eight vertices, then minimize total contacts.
Measure capacity and pair counts without a target graph or ring domain."""
from itertools import combinations
from pathlib import Path
import json
from pysat.solvers import Solver
from check_spoke_seed_entry_spoke_write import build_to_28
from check_spoke_seed_edge_boundary_write import legal, cliques, add55, verify


def room_for_four(g,A):
    n = len(g); V = set(range(n))
    rows = list(legal(g,A,set()))
    # Each sign already has a common old pair of its own sign. Therefore
    # the graph on four new vertices must have no triangle of either sign.
    assert cliques(g,A,2,True) and cliques(g,V-set.union(*rows),2,False)
    # Up to relabeling: two disjoint edges, path on four, or four-cycle.
    red = [cliques(g,V,k,True) for k in (4,3)]
    blue = [cliques(g,V,k,False) for k in (4,3)]
    for edges in [{(0,1),(2,3)}, {(0,1),(1,2),(2,3)}, {(0,1),(1,2),(2,3),(0,3)}]:
        cnf = [[i*n+v+1] for i in range(4) for v in A]
        for i in range(4):
            cnf.extend([-(i*n+v+1) for v in q] for q in red[0])
            cnf.extend([i*n+v+1 for v in q] for q in blue[0])
        for i,j in combinations(range(4),2):
            b = (i,j) in edges
            for q in (red if b else blue)[1]:
                cnf.append([(-1 if b else 1)*(k*n+v+1) for k in (i,j) for v in q])
        with Solver(name='cadical195',bootstrap_with=cnf) as sat:
            if sat.solve(): return True
    return False


def pair_count(h,A):
    V = set(range(len(h)))
    rows = list(legal(h,A,set()))
    assert cliques(h,V-set.union(*rows),3,False) and cliques(h,A,2,True)
    # New pair must be first. Exclude all pairs with a common first triangle.
    masks = [sum(1<<v for v in r) for r in rows]
    blocks = []
    for q in cliques(h,V,3,True):
        t = sum(1<<v for v in q)
        blocks.append((t,sum(1<<j for j,m in enumerate(masks) if m&t==t)))
    count = 0
    for i,m in enumerate(masks):
        blocked = 0
        for t,idx in blocks:
            if m&t==t: blocked |= idx
        assert blocked & (1<<i)  # no pair with identical old links
        count += len(rows)-blocked.bit_count()
    assert count%2==0
    return count//2, rows


def audit():
    g,S,A = build_to_28(); seed=set(range(5))
    assert not room_for_four(g,A)
    # Legal three-vertex extension, independently checked one row at a time.
    h=g
    for extras in [{8,9,10,11,12,13,14,15,17,18,19,21},
                   {8,9,10,11,12,17,21,22,27}, {8,9,10,11,12,16,20,26,28,29}]:
        x=A|extras
        assert next(legal(h,x,set(range(len(h)))-x),None)==x
        h=add55(h,x)
    rows=list(legal(g,seed,set())); cost=min(len(r&S) for r in rows)
    finalists=[r for r in rows if len(r&S)==cost]
    assert len(rows)==6857 and len(finalists)==4 and cost==7
    common=set.intersection(*finalists); free=set.union(*finalists)-common
    assert common&S==seed|{7,10} and free=={14,21}
    scores=[]
    for r in finalists:
        h=add55(g,r); count,ls=pair_count(h,A)
        assert all(x.isdisjoint({13,23,25}) for x in ls)
        if 14 not in r:
            assert count==0 and all({3,7,14}<=x for x in ls)
        scores.append((r,count,len(ls)))
    pool=[r for r,c,_ in scores if c]; low=min(map(len,pool))
    row,=[r for r in pool if len(r)==low]
    h=add55(g,row)
    receipt=Path(__file__).with_name('spoke_tip_split_42.json')
    assert [sorted(i for i in ns if i<j) for j,ns in enumerate(h)]==json.loads(receipt.read_text())['first_contacts_per_row'][:29]
    verify(receipt)
    print('free links, next meet-eight rows, unordered pairs',sorted((sorted(r&free),n,c) for r,c,n in scores))


if __name__=='__main__':
    audit()
