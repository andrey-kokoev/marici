"""Test the original directed mark against the bisector of an outside/seed pair."""
from itertools import combinations
from collections import Counter,defaultdict
from check_mark_length_completion import V,setup,pair,Solver
from check_seed_list_closure import closure


def sign(x):return (x>0)-(x<0)


def side(z,s,u):
    # Positive on the seed side; zero on the perpendicular bisector.
    return sign(sum((a-b)**2-(a-c)**2 for a,b,c in zip(z,u,s)))


if __name__=='__main__':
    sites,_,ordered,metric=setup();pins=ordered|metric
    fours=[tuple(combinations(f,2)) for f in combinations(sites,4)]
    known,_=closure(pins,fours);ids={e:k for k,e in enumerate(combinations(sites,2),1)}
    tests={pair(s,u):tuple(side(z,s,u) for z in V[:2]) for u in sites if u not in V for s in V}
    clauses=[[ids[e] if b else -ids[e]] for e,b in pins.items()]
    for row in fours:
        r=[ids[e] for e in row];clauses.extend([r,[-k for k in r]])
    with Solver(name='cadical195',bootstrap_with=clauses) as solver:
        assert solver.solve();model=set(solver.get_model());solver.add_clause([-k for k in model]);assert not solver.solve()
    truth=lambda e:ids[e] in model
    for name,edges in [('all',tests),('open',tests.keys()-known.keys())]:
        cm=Counter((tests[e]==(1,-1),truth(e)) for e in edges);print(name,cm)
    groups=defaultdict(dict)
    for e in sorted(tests.keys()-known.keys()):groups[tests[e]].setdefault(truth(e),e)
    for k,g in groups.items():
        if len(g)==2:print(k,{b:tuple(tuple(map(int,p)) for p in e) for b,e in g.items()})
    for e in [pair((3,0),(-1,2)),pair((-1,0),(3,2))]: print('mirror witness',e,tests[e],truth(e))
