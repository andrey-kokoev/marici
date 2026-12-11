"""Read a pair by comparing its midpoint to the ordered mark ends. Exact audit."""
from itertools import combinations
from collections import Counter,defaultdict
from check_mark_length_completion import V,setup,Solver


def record(u,v,p,q):
    def scaled(t):return sum((a+b-2*c)**2 for a,b,c in zip(u,v,t))
    return scaled(p),scaled(q),sum((a-b)**2 for a,b in zip(u,v))


if __name__=='__main__':
    sites,_,o,m=setup();ids={e:i for i,e in enumerate(combinations(sites,2),1)}
    obs={e:record(*e,*V[:2]) for e in ids};assert all(x==record(*e[::-1],*V[:2]) for e,x in obs.items())
    clauses=[[ids[e] if b else -ids[e]] for e,b in (o|m).items()]
    for f in combinations(sites,4):
        r=[ids[e] for e in combinations(f,2)];clauses.extend([r,[-k for k in r]])
    with Solver(name='cadical195',bootstrap_with=clauses) as s:
        assert s.solve();model=set(s.get_model());s.add_clause([-k for k in model]);assert not s.solve()
    counts=Counter();groups=defaultdict(list)
    for e,(a,b,n) in obs.items():
        truth=ids[e] in model;counts[('root' if a<b else 'tip' if b<a else 'tie'),truth]+=1;groups[a,b,n].append((e,truth))
    mixed=[(k,g) for k,g in groups.items() if len({b for _,b in g})>1];print(counts);print('records',len(groups),'mixed',len(mixed));print(mixed[:4])
