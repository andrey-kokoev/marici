"""After the entry write, keep a four-vertex seed path in the other sign.
Choose the deletion closest to the inherited frame origin on the seed."""
from itertools import combinations
from random import Random
from check_shared_exhausted_entry import (homogeneous,put,sizes,exhausted_entry,pole,
    orbit_extensions,complete,step,initial_pair,two_arm_step,shared_square)


def choose(h,seed,origin,entry_sign):
    V=set(range(len(h))); bounds=sizes(h)
    assert origin in seed and len(seed)==5 and all(len(h[v]&seed)==2 for v in seed)
    dist={origin:0}; front={origin}
    while front:
        layer=set.union(*(h[v]&seed for v in front))-dist.keys()
        for v in layer: dist[v]=dist[next(iter(front))]+1
        front=layer
    table=[]
    for v in seed:
        path=seed-{v}; r=V-path if entry_sign else path
        counts=tuple(sum(homogeneous(h,t,b) for t in combinations(w,k))
                     for w,k,b in zip((r,V-r),bounds,(True,False)))
        table.append((v,r,counts))
    pool=[(v,r) for v,r,c in table if c==(0,0)]
    best=min(dist[v] for v,r in pool)
    (v,r),=[x for x in pool if dist[x[0]]==best]
    return r,v,table,dist


def audit():
    from check_spoke_tip_split_write import writes
    from check_source_boundary_write import path_position,pivot
    p,_=two_arm_step(initial_pair()); g,C,U=shared_square(p,(0,1));seed=set(range(5));eight=set(range(8))
    orbits=(C,U,tuple(range(8,12)));rot={o[i]:o[(i+1)%4] for o in orbits for i in range(4)};rot[12]=12
    for r,gain in step(g,C,U,0):
        if sum(gain)!=1:continue
        h,_=complete(put(g,r),C,U);bounds=sizes(h);f,rows,_=pole(h,orbits)
        xs=orbit_extensions(f,rows,rot,bounds)
        if xs:(f,_,_),=xs
        (sign,row,_,_,_),_=exhausted_entry(f,seed,eight);h=put(f,row)
        q,v,table,d=choose(h,seed,C[0],sign)
        assert sizes(put(h,q))==(3,4)
        if sign: assert q==writes(h,eight)[1]
        else: assert q==path_position(h,pivot(h))[-1]
        perm=list(range(len(h)));Random(1418).shuffle(perm);pi=lambda s:{perm[i] for i in s}
        moved=[set() for _ in h]
        for i,w in enumerate(h):moved[perm[i]]=pi(w)
        assert choose(moved,pi(seed),perm[C[0]],sign)[0]==pi(q)
        print(len(h),'legal omissions and distances',sorted((i,d[i]) for i,_,c in table if c==(0,0)),
              'selected',v,'first contacts',sorted(q))

if __name__=='__main__': audit()
