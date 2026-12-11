"""Euclidean metric predicate on two diameter circles. Exact; no square roots."""
from collections import Counter,defaultdict
from itertools import combinations
from check_mark_length_completion import V,setup,Solver


def circles(u,v,p,q):
    # Squared radii and squared center distance, all scaled by four.
    a=sum((x-y)**2 for x,y in zip(u,v));b=sum((x-y)**2 for x,y in zip(p,q))
    c=sum((i+j-k-l)**2 for i,j,k,l in zip(u,v,p,q));t=c-a-b
    h=4*a*b-t*t
    if c==0 and a==b:kind='coincident'
    elif h==0:kind='tangent'
    elif h>0:kind='cross'
    else:kind='apart' if t>0 else 'nested'
    return kind,(a,b,c)


if __name__=='__main__':
    sites,_,o,m=setup();ids={e:i for i,e in enumerate(combinations(sites,2),1)}
    obs={e:circles(*e,*V[:2]) for e in ids};assert all(val==circles(*e[::-1],*V[:2]) for e,val in obs.items())
    clauses=[[ids[e] if b else -ids[e]] for e,b in (o|m).items()]
    for four in combinations(sites,4):
        r=[ids[e] for e in combinations(four,2)];clauses.extend([r,[-i for i in r]])
    with Solver(name='cadical195',bootstrap_with=clauses) as s:
        assert s.solve();model=set(s.get_model());s.add_clause([-i for i in model]);assert not s.solve()
    counts=Counter();groups=defaultdict(list);strong=defaultdict(list)
    for e,(kind,metric) in obs.items():
        b=ids[e] in model;counts[kind,b]+=1;groups[metric].append(b)
        if not set(e)&set(V[:2]):strong[metric,tuple(y-x for x,y in zip(*e))].append((e,b,kind))
    print(counts);print('correct',sum(n for (k,b),n in counts.items() if (k=='cross')==b));print('records',len(groups),'mixed',sum(len(set(g))>1 for g in groups.values()))
    for k,g in strong.items():
        if len({b for _,b,_ in g})>1:print(k,g)
