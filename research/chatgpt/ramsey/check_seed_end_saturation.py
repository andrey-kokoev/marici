"""Catalogue-free conditional theorem on the order-15 prefix.
Not a growth or stopping rule. Assumes the earlier, independently checked
bound of at most two new first neighbors of p in an order-24 extension.
Exclude every deficient star which fills both end edges OR five old edges.
"""
from itertools import combinations
from check_entry_star_audit import base,stars,case_formula
from check_preparation_rigidity import certified_unsat
from check_boundary_orientation import matrix,legal


def five_at_23():
    h,p=base();m=matrix(h)
    rows=[(0,4,8,9,12,13),(1,3,5,6,8,11,13,15),(0,2,3,7,8,11,12),
          (1,2,4,6,9,10,12,16,17),(0,1,5,6,7,9,11,17,18),(3,5,7,9,10,12,15,16,18),
          (0,2,4,5,6,7,8,9,10,17),(2,3,4,6,8,10,11,15,19,20)]
    for j,r in enumerate(rows,15):m.update({(i,j):i in r for i in range(j)})
    legal(m,23)
    def neighbors(v):return {i for i in range(23) if i!=v and m[tuple(sorted((i,v)))]}
    assert [len(neighbors(v)&neighbors(p)) for v in (0,1,3,4,6,10)]==[4,4,4,4,4,3]


def cases():
    h,p=base();N=h[p];D={i for i in N if len(h[i]&N)==3}
    pi=dict(enumerate(range(15)))
    for a,b in ((0,1),(3,4),(5,8),(6,10),(7,12),(9,11)):pi[a],pi[b]=b,a
    assert all({pi[j] for j in r}==h[pi[i]] for i,r in enumerate(h))
    assert D=={0,1,3,4,6,10}
    ans={};total=0
    for level in stars(h,p)[:3]:
        for G,seq in level:
            filled={i for i in D if len(G[i])==4}
            if filled==D or not ({0,1}<=filled or len(filled)==5):continue
            # Only 2 added vertices can realize either antecedent. Labels
            # are fixed by sorted old traces. The involution may swap them.
            assert len(seq)==2
            mirror=tuple(sorted(tuple(sorted(pi[i] for i in row)) for row in seq))
            key=(min(seq,mirror),16 in G[15]);total+=1
            if seq<=mirror:ans[key]=(G,seq)
    assert len(ans)==13 and total==22
    return ans


def certify(key):
    h,p=base();G,seq=cases()[key]
    _,_,cs=case_formula(h,p,G,seq)
    return key,certified_unsat(cs)


def check(workers=1):
    five_at_23()
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for key,steps in pool.map(certify,cases()):
            print(key,steps,flush=True)

if __name__=='__main__':
    import sys
    check(int(sys.argv[1]) if len(sys.argv)>1 else 1)
