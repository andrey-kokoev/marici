"""Exact PGA line offsets and projected positions, combined by finite-segment distance."""
from fractions import Fraction as F
from itertools import combinations
from collections import Counter,defaultdict
from check_mark_length_completion import V,setup,Solver


def sub(a,b):return tuple(i-j for i,j in zip(a,b))
def dot(a,b):return sum(i*j for i,j in zip(a,b))


def record(u,v,p,q):
    d=sub(v,u);n=dot(d,d);off=[];pos=[];dist=[]
    for z in (p,q):
        h=sub(z,u);t=F(dot(d,h),n);r=F((d[0]*h[1]-d[1]*h[0])**2,n)
        off.append(r);pos.append(t);dist.append(r+n*(t-max(0,min(1,t)))**2)
    return tuple(off),tuple(dist),min(tuple(pos),tuple(1-t for t in pos))


if __name__=='__main__':
    sites,_,o,m=setup();ids={e:i for i,e in enumerate(combinations(sites,2),1)};obs={e:record(*e,*V[:2]) for e in ids};assert all(val==record(*e[::-1],*V[:2]) for e,val in obs.items())
    clauses=[[ids[e] if b else -ids[e]] for e,b in (o|m).items()]
    for f in combinations(sites,4):
        r=[ids[e] for e in combinations(f,2)];clauses.extend([r,[-k for k in r]])
    with Solver(name='cadical195',bootstrap_with=clauses) as s:
        assert s.solve();model=set(s.get_model());s.add_clause([-k for k in model]);assert not s.solve()
    counts=Counter();tables=[defaultdict(dict) for _ in range(4)]
    for e,(off,dist,pos) in obs.items():
        b=ids[e] in model;a,c=dist;counts['root' if a<c else 'tip' if c<a else 'tie',b]+=1
        n=dot(sub(*e),sub(*e))
        for tab,k in zip(tables,(off,dist,(off,pos),(off,pos,n))):tab[k].setdefault(b,e)
    print(counts)
    for tab in tables:
        bad=[(k,g) for k,g in tab.items() if len(g)==2];print('distinct',len(tab),'mixed',len(bad),'sample',bad[:1]);
    for k,g in tables[1].items():
        if len(g)==2 and 0<min(k)<max(k) and all(not set(e)&set(V[:2]) for e in g.values()):print('strict witness',k,g);break
