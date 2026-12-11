"""Reflect the free mark vector in the pair join and test first-order approach."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import combinations
from check_mark_length_completion import V,setup,Solver


def sub(p,q):return tuple(x-y for x,y in zip(p,q))
def dot(p,q):return sum(x*y for x,y in zip(p,q))


def read(u,v,p,q):
    d=sub(v,u);m=sub(q,p);n=dot(d,d)
    # Reflection of the free vector (translations cancel), scaled by n.
    w=tuple(2*dot(m,d)*t-n*s for t,s in zip(d,m))
    toward=lambda e:tuple(2*z-x-y for z,x,y in zip(e,u,v))
    a,b=toward(p),toward(q);da,db=dot(a,a),dot(b,b)
    if da==db:return 'tied ends',None
    # score is minus the derivative of squared distance along the reflected vector.
    score=F(dot(w,a if da<db else b),n)
    return ('closer' if score>0 else 'farther' if score<0 else 'stationary'),('root' if da<db else 'tip',score)


if __name__=='__main__':
    sites,_,o,m=setup();ids={e:i for i,e in enumerate(combinations(sites,2),1)}
    obs={e:read(*e,*V[:2]) for e in ids};assert all(val==read(*e[::-1],*V[:2]) for e,val in obs.items())
    clauses=[[ids[e] if b else -ids[e]] for e,b in (o|m).items()]
    for f in combinations(sites,4):
        r=[ids[e] for e in combinations(f,2)];clauses.extend([r,[-k for k in r]])
    with Solver(name='cadical195',bootstrap_with=clauses) as s:
        assert s.solve();model=set(s.get_model());s.add_clause([-k for k in model]);assert not s.solve()
    counts=Counter();g=defaultdict(dict)
    for e,(kind,key) in obs.items():
        b=ids[e] in model;counts[kind,b]+=1
        if kind in ('closer','farther') and not set(e)&set(V[:2]):g[key][b]=e
    print(counts);print('opposite answers at same nonzero score and end:',next(((k,v) for k,v in g.items() if len(v)==2),None))
