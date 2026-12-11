"""Test the omitted seed vertex as a guide to the next [4,5] write.
Selection uses only the live graph, seed path and sign. Compare to the
two local reference writers after scoring, not as input to the counts."""
from itertools import combinations
from pysat.solvers import Solver
from check_shared_seed_path_write import (put,sizes,choose,homogeneous,exhausted_entry,
    pole,orbit_extensions,complete,step,initial_pair,two_arm_step,shared_square)


def candidates(g,seed,omitted,D):
    V=set(range(len(g))); path=seed-{omitted}; bounds=sizes(g)
    ends={v for v in path if len(g[v]&path)==1}; assert ends==path&g[omitted] and len(ends)==2
    cnf=[[(-1 if b else 1)*(i+1) for i in t] for b,k in zip((True,False),bounds)
         for t in combinations(V,k) if homogeneous(g,t,b)]
    with Solver(name='cadical195',bootstrap_with=cnf) as s:
        rows=[{j-1 for j in model if j>0} for model in s.enum_models()]
    pools={e:[r for r in rows if r&path==(path-{e} if D else {e})] for e in ends}
    least=min(len(p) for p in pools.values() if p)
    end,=[e for e,p in pools.items() if len(p)==least]
    return rows,end,pools


def scores(g,rows,pool):
    # Two new first-linked vertices cannot share a first edge. Two new
    # second-linked vertices cannot share a second triangle among their misses.
    mask=lambda r:sum(1<<v for v in r); ms=list(map(mask,rows)); V=set(range(len(g)))
    blocks=[[(t,sum(1<<j for j,x in enumerate(ms) if x&t==(t if b else 0)))
             for t in (mask(q) for q in combinations(V,k) if homogeneous(g,q,b))]
            for b,k in [(True,2),(False,3)]]
    out={}
    for r in pool:
        s=mask(r);n=0
        for b,G in zip((True,False),blocks):
            bad=0
            for t,idx in G:
                if s&t==(t if b else 0):bad|=idx
            n+=len(ms)-bad.bit_count()
        out[frozenset(r)]=n
    return out


def audit():
    from check_spoke_far_end_write import local
    from check_pivot_preparation import prepare
    p,_=two_arm_step(initial_pair()); g,C,U=shared_square(p,(0,1)); seed=set(range(5));A=set(range(8))
    O=(C,U,tuple(range(8,12)));rot={o[i]:o[(i+1)%4] for o in O for i in range(4)};rot[12]=12
    for r,gain in step(g,C,U,0):
        if sum(gain)!=1:continue
        h,_=complete(put(g,r),C,U);bounds=sizes(h);f,rs,_=pole(h,O)
        ex=orbit_extensions(f,rs,rot,bounds)
        if ex:(f,_,_),=ex
        (D,r,_,_,_),_=exhausted_entry(f,seed,A); h=put(f,r)
        r,i,_,_=choose(h,seed,C[0],D);h=put(h,r)
        rows,e,pools=candidates(h,seed,i,D);s=scores(h,rows,pools[e])
        ref=local(h,set(range(len(f))),A)[1] if D else prepare(h)[1]
        assert ref in pools[e];n=s[frozenset(ref)];high=max(s.values());better=sum(v>n for v in s.values())
        assert (n,high,better)==((3598,3744,30) if D else (2264,3008,97))
        print(len(h),'omitted',i,'pools',{k:len(v) for k,v in pools.items()},'selected end',e,
              'reference successors',n,'best',high,'better rows',better)

if __name__=='__main__':audit()
