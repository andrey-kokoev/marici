"""Reverse audit: enumerate induced [3,3] seeds inside the marked [4,4] model."""
from itertools import combinations
from collections import Counter
from check_mark_length_completion import setup,V,pair,Solver


def audit():
    sites,_,o,m=setup(); ids={e:k for k,e in enumerate(combinations(sites,2),1)}
    clauses=[[ids[e] if b else -ids[e]] for e,b in (o|m).items()]
    for f in combinations(sites,4):
        r=[ids[e] for e in combinations(f,2)];clauses.extend([r,[-k for k in r]])
    with Solver(name='cadical195',bootstrap_with=clauses) as s:
        assert s.solve();model=set(s.get_model());s.add_clause([-k for k in model]);assert not s.solve()
    red=lambda p,q:ids[pair(p,q)] in model
    patches=[f for f in combinations(sites,5) if all(0<sum(red(*e) for e in combinations(t,2))<3 for t in combinations(f,3))]
    assert tuple(sorted(V)) in patches
    print('all:',len(patches),'with mark:',sum(set(V[:2])<=set(f) for f in patches))
    profiles={p:tuple(i for i,q in enumerate(V) if red(p,q)) for p in sites if p not in V}
    print('seed profiles:',Counter(profiles.values()))
    forced=0
    for p,q in combinations(profiles,2):
        forbidden={b for b in (True,False) if any(red(i,j)==b and all(red(x,y)==b for x in (p,q) for y in (i,j)) for i,j in combinations(V,2))}
        assert red(p,q) not in forbidden
        forced+=bool(forbidden)
    print('exterior pairs forced by two seed witnesses:',forced,'of',len(list(combinations(profiles,2))))

if __name__=='__main__':audit()
