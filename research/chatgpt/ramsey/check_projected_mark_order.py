"""Audit relative order on the pair join. Coarse and full tests use only U,V,P,Q."""
from itertools import combinations
from collections import Counter,defaultdict
from check_project_mark_to_segment import projections
from check_mark_length_completion import V,setup,Solver


def record(u,v,p,q):
    a,b=projections(u,v,p,q)
    def ranks(a,b):
        ts=(0,1,a,b);xs=sorted(set(ts));return tuple(xs.index(t) for t in ts)
    return 0<b<1,min(ranks(a,b),ranks(1-a,1-b))


if __name__=='__main__':
    sites,_,o,m=setup();ids={e:i for i,e in enumerate(combinations(sites,2),1)};obs={e:record(*e,*V[:2]) for e in ids};assert all(val==record(*e[::-1],*V[:2]) for e,val in obs.items())
    clauses=[[ids[e] if b else -ids[e]] for e,b in (o|m).items()]
    for f in combinations(sites,4):
        r=[ids[e] for e in combinations(f,2)];clauses.extend([r,[-k for k in r]])
    with Solver(name='cadical195',bootstrap_with=clauses) as s:
        assert s.solve();model=set(s.get_model());s.add_clause([-k for k in model]);assert not s.solve()
    counts=Counter();g=defaultdict(set);strict=defaultdict(dict)
    for e,(inside,key) in obs.items():
        b=ids[e] in model;counts[inside,b]+=1;g[key].add(b)
        if inside and len(set(key))==4 and not set(e)&set(V[:2]):strict[e[0],key].setdefault(b,e)
    print('counts',counts,'order types',len(g),'mixed',sum(len(bs)>1 for bs in g.values()))
    print('shared endpoint witness',next((v for v in strict.values() if len(v)==2),None))
