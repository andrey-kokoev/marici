"""External reachability audit for the order-16 [3,5] frontier, not a write rule.
New labels are interchangeable within each pair of contacts to 14 and 15.
"""
from itertools import combinations
from check_inherited_frontier_row import prefix,frontier_row
from check_companion_side_growth import constraints


def state():
    g=prefix(13);r,_=frontier_row(g,set(range(5)),set(range(8)),(3,5),(4,5));g.append(r)
    for i in r:g[i].add(15)
    return g


def profiles(n):
    # 14 has 11 neighbors and 15 has 9; either red neighborhood has at
    # most R(3,5)-1 = 13 vertices. Their common blue neighborhood has
    # three old vertices and at most R(4,3)-1 = 8 vertices in all.
    for both in range(3):
        for left in range(3-both):
            for right in range(5-both):
                neither=n-both-left-right
                if 0<=neither<=5:yield neither,right,left,both


def audit(n,budget,parent=False):
    from pysat.solvers import Solver
    g=prefix(13) if parent else state();old=len(g);pivots=(13,14) if parent else (14,15)
    if not parent:
        # Meeting 13 excludes 14 and 15: each pair already has four common neighbors.
        W={3,4,6,8};assert all(g[13]&g[i]==W for i in (14,15))
        assert all(j not in g[i] for i,j in combinations(W,2))
        # Missing 2 would force both 0 and 1 with the blue triples (14,15,2).
        assert all(j not in g[i] for u in (0,1) for i,j in combinations([2,14,15,u],2))
        assert 1 in g[0] and {0,1,2}<=g[13] and W<=g[2]
    V=range(old+n);fixed={p:p[1] in g[p[0]] for p in combinations(range(old),2)}
    ids={p:k+1 for k,p in enumerate(p for p in combinations(V,2) if p not in fixed)}
    base=[[(1 if c else -1)*ids[p] for p,c in q] for q,_ in constraints(V,fixed)];last=len(ids)
    # Sort old links within each pivot profile. The first two lex keys are 14,15.
    for a in range(old,old+n-1):
        prev=0
        for i in [*pivots,*(i for i in range(old) if i not in pivots)]:
            x,y=ids[i,a],ids[i,a+1];cond=[-prev] if prev else []
            base.append(cond+[-x,y]);last+=1;base.extend((cond+[x,y,last],cond+[-x,-y,last]));prev=last
    unknown=0;excluded=0
    with Solver(name='cadical195',bootstrap_with=base) as s:
        cases=profiles(n) if not parent else ((n-a-b,b,a,0) for a in range(14-len(g[13])) for b in range(14-len(g[14])) if a+b<=n)
        if parent:assert 14 in g[13] and len(g[13]&g[14])==4
        for prof in cases:
            roles=[(c,d) for (c,d),k in zip([(0,0),(0,1),(1,0),(1,1)],prof) for _ in range(k)]
            units=[(1 if col else -1)*ids[i,j] for j,role in zip(V[old:],roles) for i,col in zip(pivots,role)]
            if not parent:units.extend(-ids[13,j] for j in V[old:])
            s.conf_budget(budget);ans=s.solve_limited(assumptions=units)
            if ans:
                from check_live_contact_guard import bad
                m=set(s.get_model());h=[v.copy() for v in g]+[set() for _ in roles]
                for (i,j),p in ids.items():
                    if p in m:h[i].add(j);h[j].add(i)
                assert bad(h,old) is None
            print(prof,ans,flush=True)
            if ans:return True
            if ans is None:unknown+=1
            else:excluded+=1
    print('excluded',excluded,'unresolved',unknown,flush=True)
    return None if unknown else False

if __name__=='__main__':
    import sys
    audit(int(sys.argv[1]),int(sys.argv[2]),'parent' in sys.argv[3:])
