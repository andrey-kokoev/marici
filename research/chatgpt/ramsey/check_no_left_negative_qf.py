"""Search for a common prefix proof at t(P) when Q/d(N) is negative."""
from check_no_left_reflected_matching import data,combinations,pivot,Solver
from pysat.examples.hitman import Hitman


def check(rows,common=False):
    ns=sorted(s for s in set.intersection(*(set(ns) for ns,t in rows)) if s<=15)
    v={e:next(iter(z)) if len(z:={t[e] for ns,t in rows})==1 else 0 for e in combinations(ns,2)}
    assert v[1,15]==0;v[1,15]=2
    ids={e:i for i,e in enumerate(v,1)};groups={}
    for q in combinations(ns,4):
        es=[e for e in combinations(q,2) if e!=pivot]
        cs=tuple(tuple(ids[e]*(3-2*b) for e in es if not v[e]) for b in (1,2) if not any(v[e]==b for e in es))
        if cs:groups.setdefault(cs,q)
    acts=dict(enumerate(groups,200));gates=[[-a,*c] for a,cs in acts.items() for c in cs]
    with Solver(name='g4',bootstrap_with=gates) as s, Hitman(htype='sorted') as hit:
        assert not s.solve(assumptions=list(acts))
        while True:
            hs=hit.get() or []
            if not s.solve(assumptions=hs):break
            m=set(s.get_model());keep={a for a,cs in acts.items() if all(any(l in m for l in c) for c in cs)}
            for a in acts:
                if a not in keep and s.solve(assumptions=[*keep,a]):keep.add(a)
            hit.hit(set(acts)-keep)
        print('Minimum:',len(hs))
        for a in hs:print(groups[acts[a]], [[('+' if l>0 else '-',list(v)[abs(l)-1]) for l in c] for c in acts[a]])
        if not common:return len(hs)
        assert len(hs)==9
        def force(q,e,b):
            assert e in set(combinations(sorted(q),2)) and not v[e]
            assert all(v[h]==3-b for h in combinations(sorted(q),2) if h not in (e,pivot))
            v[e]=b
        force((1,3,9,15),(9,15),1)
        force((4,8,9,15),(8,15),2)
        force((1,8,14,15),(14,15),1)
        force((4,9,14,15),(4,14),2)
        force((1,4,11,14),(1,11),1)
        force((1,5,10,11),(5,10),2)
        force((0,4,10,15),(10,15),2)
        force((5,8,10,15),(5,15),1)
        assert all(v[e]==1 for e in combinations((5,9,14,15),2))

def run():
    rows=[r for r in data() if r[1][1,14]==2];assert len(rows)==3
    check(rows,common=True)
    for r in rows:assert check([r])==(6 if r[1][1,11]==1 else 4)
    assert check([r for r in rows if r[1][1,11]==1])==6

if __name__=='__main__':run()
