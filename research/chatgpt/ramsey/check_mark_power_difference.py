"""Can squared-distance differences at the mark determine an isolated pair?"""
from collections import defaultdict
from itertools import combinations
from check_mark_length_completion import V,setup,Solver


def norm2(p,q):return sum((x-y)**2 for x,y in zip(p,q))


def records(u,v,p,q):
    a,b=(norm2(v,t)-norm2(u,t) for t in (p,q))
    return abs(a),min((a,b),(-a,-b)),(min((a,b),(-a,-b)),norm2(u,v))


if __name__=='__main__':
    sites,_,o,m=setup();ids={e:i for i,e in enumerate(combinations(sites,2),1)}
    tables=[defaultdict(list) for _ in range(3)]
    for e in ids:
        r=records(*e,*V[:2]);assert r==records(*e[::-1],*V[:2])
        for tab,k in zip(tables,r):tab[k].append(e)
    clauses=[[ids[e] if b else -ids[e]] for e,b in (o|m).items()]
    for f in combinations(sites,4):
        row=[ids[e] for e in combinations(f,2)];clauses.extend([row,[-x for x in row]])
    with Solver(name='cadical195',bootstrap_with=clauses) as s:
        assert s.solve();model=set(s.get_model());s.add_clause([-k for k in model]);assert not s.solve()
    for tab in tables:
        mixed=[es for es in tab.values() if len({ids[e] in model for e in es})==2]
        print('distinct, mixed:',len(tab),len(mixed))
    red=((0,2),(0,3));blue=((2,2),(2,3))
    assert ids[red] in model and ids[blue] not in model
    assert records(*red,*V[:2])==records(*blue,*V[:2])
    print('translated unit segments:',red,blue,records(*red,*V[:2]))
