"""Audit only: minimize the primary row's required first hits on H, with
its original entry/eight-side trace fixed. Never selects a row or a stop.
The solver ranges over ALL completions including the regular entry star.
Positive counterexamples are stored explicitly and checked without a solver.
"""
from check_entry_star_audit import base,stars
from check_boundary_orientation import matrix,legal
from check_split_entry_misses import split,analysis_cases,star_key
from check_preparation_rigidity import certified_unsat
from check_finish_edge_bound import masks,rup
from functools import lru_cache
from itertools import combinations

# Found by external catalogue audit. The checks of these existence
# witnesses need neither the catalogue file nor its completeness theorem.
# Each row lists first contacts to every preceding vertex.
WITNESSES={11:[(0,1,4,5,10,11,14),(0,2,3,6,8,11,14,15),(0,2,3,5,7,8,11,12),
    (2,4,5,6,9,12,15,17),(0,1,7,8,9,10,16,17,18),(0,1,2,4,6,7,9,12),
    (1,2,3,8,9,10,11,12,18,20),(1,5,6,7,9,11,13,16,19,20),
    (3,4,7,8,9,10,11,12,13,15,22)],
 5:[(3,5,8,9,10,11,13),(0,1,4,10,11,14),(4,5,6,7,8,12,13,15),
    (1,2,5,6,7,9,11,14),(2,4,5,6,9,10,12,16),(0,2,3,5,7,8,11,16,19),
    (2,3,4,7,9,10,15,16,17,18),(0,1,7,8,9,10,12,18,19,20),
    (0,1,2,3,4,5,6,8,9,10,11,12)]}


def witnesses():
    h,p=base();y=len(h)-1;old=matrix(h);P=dict(enumerate(range(24)))
    for a,b in ((0,1),(3,4),(5,8),(6,10),(7,12),(9,11)):P[a],P[b]=b,a
    H=set(range(p))-h[p];squares=[set(q) for q in combinations(sorted(H),4) if all(len(h[i]&set(q))==2 for i in q)]
    assert squares==[{5,8,9,11}] and H-squares[0]=={7,12}
    checked=set()
    for v,rows in WITNESSES.items():
        w={**old,(v,y):False}
        for j,r in enumerate(rows,len(h)):w.update({(i,j):i in r for i in range(j)})
        for z,m in [(v,w),(P[v],{tuple(sorted((P[a],P[b]))):c for (a,b),c in w.items()})]:
            legal(m,24);checked.add(z);assert {e for e in old if old[e]!=m[e]}=={(z,y)}
            def N(i):return {j for j in range(24) if i!=j and m[tuple(sorted((i,j)))]}
            sizes=tuple(len(N(p)&N(i)) for i in (0,1,3,4,6,10));orig=h[p]&set(range(p))
            assert not any(N(j)&orig==N(i)&orig for j in N(p)-h[p] for i in (0,1))
            print('Omit',z,': six common counts',sizes)
    assert checked==squares[0]
    # Sharp order qualification: both interior path links can be absent at 23.
    r23=[(0,1,2,5,6,9,12),(1,2,3,8,9,10,11,12,15),(0,1,3,5,6,8,11,12),
         (1,2,3,4,5,7,10,12,14,15,17),(0,1,3,4,6,7,9,16),(1,2,3,4,7,8,11,12,15),
         (4,5,6,7,10,11,12,13,16,19),(1,2,5,7,8,9,10,17,19,20)]
    near={**old,(7,14):False,(12,14):False}
    for j,r in enumerate(r23,15):near.update({(i,j):i in r for i in range(j)})
    legal(near,23)


@lru_cache(None)
def cases():
    h,p=base();C=analysis_cases().copy();unit=dict(enumerate(range(len(h))))
    for level in stars(h,p):
        for G,s in level:
            if all(len(r)==4 for r in G.values()):C[star_key(h,G,s,unit)]=(G,s)
    # Keep the old side-exchanging involution of the exterior path: it
    # interchanges the two released links and fixes their joint clause.
    assert len(C)==66
    return C


def refute(key):
    h,p=base();G,seq=cases()[key];count=steps=0;opened=((7,14),(12,14))
    for k in range(24-len(h)-len(seq)+1):
        result=split(h,p,G,seq,k,with_ids=True,open_cross=opened)
        if result is None:continue
        f,ids,cs=result;cs.append([-ids[e] for e in opened]);count+=1
        if not rup([masks(c) for c in cs],0,0):steps+=certified_unsat(cs)
    return count,steps


def check(workers):
    from concurrent.futures import ProcessPoolExecutor
    witnesses();count=steps=0
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for i,(n,s) in enumerate(pool.map(refute,cases()),1):
            count+=n;steps+=s
            if i%10==0:print('checked',i,'stars',flush=True)
    print('Both path-interior hits necessary at 24:',count,'formulas;',steps,'RUP additions plus immediate conflicts.')

if __name__=='__main__':
    import sys
    if '--witnesses' in sys.argv:witnesses()
    else:check(int(sys.argv[1]) if len(sys.argv)>1 else 1)
