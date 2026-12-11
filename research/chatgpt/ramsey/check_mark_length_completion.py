"""Metric pin on the reflected sites. SAT is an audit, not a PGA operation."""
from itertools import combinations
from check_ordered_reflection_transport import V, construct, pair, Solver


def norm2(e):return sum((x-y)**2 for x,y in zip(*e))


def setup():
    sites,base,ordered=construct(); edges=list(combinations(sites,2))
    metric={e:True for e in edges if norm2(e)==norm2(V[:2])}
    assert all(ordered.get(e,True) for e in metric)
    return sites,base,ordered,metric


def verify_iso(sites,red):
    # Post-check only, against the residue chart verified by QuarterTurn17Readout.agda.
    residues={i*i%17 for i in range(1,17)}
    def visit(m):
        if len(m)==17:return m
        opts={p:[k for k in range(17) if k not in m.values() and all(
            (pair(p,q) in red)==((k-n)%17 in residues) for q,n in m.items())]
            for p in sites if p not in m}
        p=min(opts,key=lambda q:len(opts[q]))
        for k in opts[p]:
            r=visit({**m,p:k})
            if r:return r
    iso=visit({V[0]:16,V[1]:1});assert iso and len(set(iso.values()))==17
    assert all((e in red)==((iso[e[0]]-iso[e[1]])%17 in residues) for e in combinations(sites,2))


if __name__=='__main__':
    sites,base,ordered,metric=setup(); idx={e:i+1 for i,e in enumerate(combinations(sites,2))}
    clauses=[]
    for f in combinations(sites,4):
        r=[idx[e] for e in combinations(f,2)]; clauses.extend([r,[-i for i in r]])
    for pins in [base|metric,ordered|metric]:
        units=[[idx[e] if c else -idx[e]] for e,c in pins.items()]
        with Solver(name='cadical195',bootstrap_with=clauses+units) as solver:
            models=[set(m) for m in solver.enum_models()]
        print('pinned:',len(pins),'completions:',len(models))
    assert len(models)==1
    red={e for e,i in idx.items() if i in models[0]}
    assert len(red)==68 and all(0<sum(e in red for e in combinations(f,2))<6 for f in combinations(sites,4))
    verify_iso(sites,red);print('marked isomorphism verified')
