"""Filter by the capacity of each subset of pair patterns. No completion input."""
from itertools import combinations
from check_mark_view_trace import trace, edge


def insert(out, k, v):
    assert out.setdefault(k, v) == v


def allowed(known, a, b, x):
    s, t = known.get(edge(a,x)), known.get(edge(b,x))
    return sum(1 << (2*i+j) for i in (0,1) for j in (0,1)
               if (s is None or i == s) and (t is None or j == t))


def project(masks, c):
    # Patterns 00,01,10,11. Fifteen sites fill the fifteen slots.
    # If a subset of slots is full, remove it from each outside candidate.
    caps = (4,4,4,3) if c else (3,4,4,4)
    m = list(masks)
    for subset in range(1,15):
        cap = sum(n for i,n in enumerate(caps) if subset & (1 << i))
        used = sum(not (v & ~subset) for v in m)
        if used > cap:
            return None
        if used == cap:
            m = [v & ~subset if v & ~subset else v for v in m]
    return m


def step(sites, known):
    out = {}
    for a,b in combinations(sorted(sites),2):
        rest = sorted(sites-{a,b})
        e = edge(a,b)
        m = [allowed(known,a,b,x) for x in rest]
        results = {c:p for c in (False,True) if known.get(e,c)==c
                   and (p:=project(m,c)) is not None}
        assert results
        if len(results)==1 and e not in known:
            insert(out,e,next(iter(results)))
        for x,vs in zip(rest,zip(*results.values())):
            v = vs[0] if len(vs)==1 else vs[0]|vs[1]
            for k,ones in [(edge(a,x),12),(edge(b,x),10)]:
                if k not in known and (not v & ones or not v & ~ones):
                    insert(out,k,bool(v & ones))
    return out


def main():
    seed=((0,0),(2,0),(2,1),(1,2),(0,2))
    g,rows=trace(seed)
    known={e:next(iter(t.values())) for e,t in rows.items() if t}
    initial = known.copy()
    # Independent calculation of the single root-only pass in the journey.
    root = seed[0]
    inferred = {}
    for a in g.live - {root}:
        for sign in (True, False):
            pool = {x for x in g.live - {root,a} if known.get(edge(root,x)) == sign}
            if sum(known.get(edge(a,x)) == (not sign) for x in pool) == 4:
                for x in pool:
                    if edge(a,x) not in known:
                        insert(inferred,edge(a,x),sign)
    assert inferred == {edge((-2,0),(1,2)): True}
    while new:=step(g.live,known):
        print('new:',[(tuple(tuple(map(int,x)) for x in e),v) for e,v in new.items()]);known.update(new)
    assert known == {**initial, **inferred} and len(known) == 62
    print('defined:',len(known))

if __name__=='__main__':main()
