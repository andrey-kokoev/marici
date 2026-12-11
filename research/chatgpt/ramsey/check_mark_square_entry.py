"""Clip the isolated segment against the two open squares on the mark."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import combinations
from check_mark_length_completion import setup,V,Solver


def intervals(u,v,p,q):
    dx,dy=(b-a for a,b in zip(p,q));n=dx*dx+dy*dy
    def coord(z):
        x,y=(b-a for a,b in zip(p,z));return F(x*dx+y*dy,n),F(dx*y-dy*x,n)
    def clip(a,b,ranges):
        low,high=F(0),F(1)
        for x,y,(l,h) in zip(a,b,ranges):
            if x==y:
                if not l<x<h:return None
                continue
            i,j=sorted(((l-x)/(y-x),(h-x)/(y-x)));low=max(low,i);high=min(high,j)
        return (low,high) if low<high else None
    return tuple(clip(coord(u),coord(v),((0,1),(h,h+1))) for h in (-1,0))


if __name__=='__main__':
    sites,_,o,m=setup();ids={e:i for i,e in enumerate(combinations(sites,2),1)}
    obs={e:intervals(*e,*V[:2]) for e in ids}
    for e,g in obs.items():assert intervals(*e[::-1],*V[:2])==tuple(None if t is None else (1-t[1],1-t[0]) for t in g)
    c=[[ids[e] if b else -ids[e]] for e,b in (o|m).items()]
    for f in combinations(sites,4):
        r=[ids[e] for e in combinations(f,2)];c.extend([r,[-k for k in r]])
    with Solver(name='cadical195',bootstrap_with=c) as s:
        assert s.solve();model=set(s.get_model());s.add_clause([-k for k in model]);assert not s.solve()
    counts=Counter();groups=defaultdict(dict)
    for (u,v),g in obs.items():
        b=ids[u,v] in model;counts[any(g),b]+=1
        if any(g) and not set((u,v))&set(V[:2]):groups[u,g][b]=v
    print(counts);print('same start and clipping intervals',next(((k,d) for k,d in groups.items() if len(d)==2),None))
