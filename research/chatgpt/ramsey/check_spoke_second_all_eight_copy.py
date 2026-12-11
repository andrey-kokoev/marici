"""30 -> 31. There is already a vertex that meets all eight. Append a
second. Among old vertices missed by every existing all-eight vertex and
every legal all-eight row, copy one with the fewest changes. Compare all
old links except its loop. No boundary marks or target cover pairs needed.
"""
from pathlib import Path
from random import Random
import json
from check_spoke_seed_edge_boundary_write import build_to_30, legal, add55, verify
from check_spoke_disjoint_pair_trigger import covers
from check_spoke_miss_triangle_entry import local as triangle_write, write_before_cover, finish


def distances(g, rows, anchors):
    return [(min(len((r ^ g[i]) - {i}) for i in anchors), r) for r in rows]


def select(g,A):
    previous, = [ns for ns in g if A <= ns]
    rows = list(legal(g,A,set()))
    forced_miss = set(range(len(g))) - set.union(*rows)
    anchors = forced_miss - previous
    scored = distances(g,rows,anchors)
    best = min(d for d,_ in scored)
    row, = [r for d,r in scored if d == best]
    return row, rows, forced_miss, anchors


def audit():
    g,_,A = build_to_30()
    row, rows, missed, anchors = select(g,A)
    assert len(rows)==192 and anchors=={13,23,25,28}
    assert [(i,len((g[i]^row)-{i})) for i in anchors if len((g[i]^row)-{i})<=8] == [(25,8)]
    assert min(d for d,r in distances(g,rows,anchors) if r!=row)==9
    # Dropping the previous vertex's misses admits a second distance-eight
    # row. Its cover graph already has a triangle, not just a path.
    broad = distances(g,rows,missed)
    assert min(d for d,_ in broad)==8
    rival, = [r for d,r in broad if d==8 and r!=row]
    assert len((rival^g[24])-{24})==8 and 24 in g[29]
    path = {frozenset(e) for e in [(0,3),(2,4),(3,4)]}
    for r, expected, count in [(row,path,1709),(rival,path|{frozenset(e) for e in [(2,3),(2,6),(3,7)]},1600)]:
        h = add55(g,r); V = set(range(len(h)))
        ls = list(legal(h,set(),set()))
        assert len(ls)==count and not covers(A,ls)
        assert set(covers(A,[V-x for x in ls]))==expected
    perm = list(range(len(g))); Random(3031).shuffle(perm)
    pi = lambda x: {perm[i] for i in x}
    moved = [set() for _ in perm]
    for i,ns in enumerate(g):
        moved[perm[i]] = pi(ns)
    assert select(moved,pi(A))[0]==pi(row)
    parent = [ns-{29} for ns in g[:29]]
    assert not any(A<=ns for ns in parent)
    candidates = list(legal(parent,A,set()))
    prior = distances(parent,candidates,set(range(29))-set.union(*candidates))
    assert min(d for d,_ in prior)==6 and (11,g[29]) in prior
    h = add55(g,row)
    finalists,_,_ = triangle_write(h,A)
    h = add55(h,finalists[0][0])
    for last in (31,32):
        r,_,_ = write_before_cover(h,A,set(range(5)),last)
        h = add55(h,r)
    out,_ = finish(h,A,set(range(5)),33)
    receipt = Path(__file__).with_name('spoke_tip_split_42.json')
    assert [sorted(i for i in ns if i<j) for j,ns in enumerate(out)]==json.loads(receipt.read_text())['first_contacts_per_row']
    verify(receipt)
    print('all-eight rows',len(rows),'common misses',sorted(anchors),'row',sorted(row))


if __name__=='__main__':
    audit()
