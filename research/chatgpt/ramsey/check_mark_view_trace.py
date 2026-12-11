"""Trace mark views without a fitted relation. Coordinates in the Agda chart."""
from itertools import combinations
from reflected_pair_evidence import Construction, words
from check_relocated_root_row import predict, edge


def trace(seed):
    g = Construction(seed)
    root = predict(seed, 0)
    rows = {}
    for x, y in combinations(sorted(g.live), 2):
        t = {}
        for a, b in g.pair(x, y).common():
            t[a.word] = abs(a.source - b.source) in (1, 4)
        if sum((i-j)**2 for i,j in zip(x,y)) == 4:
            t['length'] = True
        rows[x,y] = t
    inherited = {e:set(t.values()) for e,t in rows.items()}
    for (x,y),t in rows.items():
        if x not in seed and y not in seed:
            for a in g.histories(x):
                for b in g.histories(y):
                    if len(a.word)!=1 or len(b.word)!=1: continue
                    vs = (seed[a.source],seed[b.source],x,y)
                    if len(set(vs))!=4: continue
                    bits = [inherited[edge(i,j)] for i,j in combinations(vs,2) if (i,j)!=(x,y)]
                    if bits[0] and all(z==bits[0] for z in bits):
                        t['four'] = not next(iter(bits[0]))
        if (x,y) in root and (x not in seed or y not in seed): t['projection']=root[x,y]
        assert len(set(t.values())) <= 1
    return g, rows


def audit():
    seed=((0,0),(2,0),(2,1),(1,2),(0,2))
    rev=(seed[1],seed[0],*reversed(seed[2:]))
    f, rows=trace(seed); b, back=trace(rev)
    transport=dict(zip(seed,rev))
    for h,k in zip(f.hinges,b.hinges):
        for x,y in zip(seed,rev):
            z=h.reflect(x); assert transport.setdefault(z,k.reflect(y))==k.reflect(y)
    for e,t in rows.items():
        target=edge(*(transport[x] for x in e)); u=back[target]
        if u and (not t or set(t.values())!=set(u.values())):
            show=lambda pair:tuple(tuple(map(int,x)) for x in pair)
            print(show(e),t,'->',show(target),u)

if __name__=='__main__': audit()
