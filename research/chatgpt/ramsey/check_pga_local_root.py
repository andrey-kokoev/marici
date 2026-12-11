"""Test nearest-root transport first. Use SAT only to audit its answers."""
from itertools import combinations
from check_reflected_pga_roundtrip import edge, norm2, join, foot


def geometry(v):
    facets = [join(v[i],v[(i+1)%5]) for i in range(1,5)]
    def flip(x,l):return tuple(2*t-u for t,u in zip(foot(x,l),x))
    return [tuple(flip(x,l) for x in v) for l in facets]


def source_color(i,j):
    return (i-j)%5 in (1,4)   # No active loop.


def predict(v,copies):
    p=v[0]; row={x:source_color(0,i) for i,x in enumerate(v) if x!=p}; nearest=[]
    for copy in copies:
        ds=[norm2(p,x) for x in copy]
        roots=[i for i,d in enumerate(ds) if d==min(ds)];nearest.append(roots)
        for j,x in enumerate(copy):
            if x in v:continue  # Only the creating copy supplies a new site's color.
            signs={source_color(i,j) for i in roots}
            assert x not in row
            row[x]=signs.pop() if len(signs)==1 else None
    return row,nearest


def audit(v,copies,row,nearest):
    from check_mark_length_completion import setup, Solver
    sites,_,ordered,metric=setup(); pins=ordered|metric
    idx={e:i+1 for i,e in enumerate(combinations(sites,2))}
    clauses=[[idx[e] if c else -idx[e]] for e,c in pins.items()]
    for four in combinations(sites,4):
        r=[idx[e] for e in combinations(four,2)]; clauses.extend([r,[-a for a in r]])
    with Solver(name='cadical195',bootstrap_with=clauses) as s:
        assert s.solve(); model=set(s.get_model()); s.add_clause([-k for k in model]); assert not s.solve()
    truth={x:idx[edge(v[0],x)] in model for x in sites if x!=v[0]}
    assert row.keys()==truth.keys()
    print('correct:',sum(row[x]==z for x,z in truth.items()),'of',len(truth),'unresolved:',sum(z is None for z in row.values()))
    print('known:',sum(row[x]==z for x,z in truth.items() if edge(v[0],x) in pins),'of',sum(edge(v[0],x) in pins for x in truth))
    for n,c in enumerate(copies):
        js=[j for j,x in enumerate(c) if x not in v]
        ok=[i for i in range(5) if all(source_color(i,j)==truth[c[j]] for j in js)]
        print('copy',n+1,'new source indices',js,'nearest',nearest[n], 'predicted',[row[c[j]] for j in js],'required',[truth[c[j]] for j in js],'possible roots',ok)


if __name__=='__main__':
    v=((-1,0),(1,0),(1,1),(0,2),(-1,2)); copies=geometry(v)
    row,nearest=predict(v,copies); audit(v,copies,row,nearest)
