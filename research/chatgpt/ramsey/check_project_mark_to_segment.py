"""Position of the projected mark on the isolated site segment (exact fractions)."""
from fractions import Fraction as F
from itertools import combinations
from collections import defaultdict,Counter
from check_mark_length_completion import setup,V,Solver


def projections(u,v,p,q):
    d=tuple(y-x for x,y in zip(u,v));n=sum(x*x for x in d)
    return tuple(F(sum((a-b)*x for a,b,x in zip(z,u,d)),n) for z in (p,q))


def read(u,v,p,q):
    t=projections(u,v,p,q);key=min(t,tuple(1-x for x in t))
    return max(t)<0 or min(t)>1,key


if __name__=='__main__':
    sites,_,o,m=setup();ids={e:i for i,e in enumerate(combinations(sites,2),1)}
    obs={e:read(*e,*V[:2]) for e in ids};assert all(val==read(*e[::-1],*V[:2]) for e,val in obs.items())
    c=[[ids[e] if b else -ids[e]] for e,b in (o|m).items()]
    for f in combinations(sites,4):
        r=[ids[e] for e in combinations(f,2)];c.extend([r,[-k for k in r]])
    with Solver(name='cadical195',bootstrap_with=c) as s:
        assert s.solve();model=set(s.get_model());s.add_clause([-k for k in model]);assert not s.solve()
    counts=Counter();groups=defaultdict(dict);strong=defaultdict(dict)
    for e,(b,key) in obs.items():
        truth=ids[e] in model;counts[b,truth]+=1;groups[key][truth]=e
        if set(e)&set(V[:2]):continue
        d=tuple(y-x for x,y in zip(*e));strong[d,projections(*e,*V[:2])][truth]=e
    print('predicted,actual:',counts);print('records',len(groups),'mixed',sum(len(v)>1 for v in groups.values()))
    mixed=[(k,g) for k,g in strong.items() if len(g)>1];print('same displacement and projections:',mixed[:2]);print('noncollapsed example:',next((a for a in mixed if a[0][1][0]!=a[0][1][1]),None))
