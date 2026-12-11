"""Audit f(t)=-1-t on the opposite hinge. The chart is recovered only for verification."""
from itertools import combinations
from check_mark_length_completion import V,setup,Solver,pair
from check_opposite_parallel_hinge import pick


def audit():
    sites,_,o,m=setup();ids={e:i for i,e in enumerate(combinations(sites,2),1)}
    clauses=[[ids[e] if v else -ids[e]] for e,v in (o|m).items()]
    for f in combinations(sites,4):
        r=[ids[e] for e in combinations(f,2)];clauses.extend([r,[-k for k in r]])
    with Solver(name='cadical195',bootstrap_with=clauses) as s:
        assert s.solve();model=set(s.get_model());s.add_clause([-k for k in model]);assert not s.solve()
    sq={i*i%17 for i in range(1,17)}
    def charts(d):
        if len(d)==17:yield d;return
        opts={p:[k for k in range(17) if k not in d.values() and all(((k-v)%17 in sq)==(ids[pair(p,q)] in model) for q,v in d.items())] for p in sites if p not in d}
        p=min(opts,key=lambda z:len(opts[z]));
        for k in opts[p]:yield from charts(d|{p:k})
    d,=charts({V[0]:16,V[1]:1});assert d[pick(V)]==0
    for p in V:
        x,y=p;q=(x,4-y);print(p,'->',q,'predicted',(-1-d[p])%17,'actual',d[q])

if __name__=='__main__':audit()
