"""Smallest earlier quartet proof of Q/tP positive => gN/tQ positive."""
from check_no_left_reflected_matching import data,combinations,pivot,Solver
from pysat.examples.hitman import Hitman


def run():
    (ns,t),=[r for r in data() if tuple(r[1][1,j] for j in (10,11,14))==(1,2,1)]
    ns=[i for i in ns if i<17];v={e:t[e] for e in combinations(ns,2)}
    assert v[1,15]==v[9,16]==0
    v.update({(1,15):1,(9,16):2});ids={e:i for i,e in enumerate(v,1)};groups={}
    for q in combinations(ns,4):
        es=[e for e in combinations(q,2) if e!=pivot]
        cs=tuple(tuple(ids[e]*(3-2*b) for e in es if not v[e]) for b in (1,2) if not any(v[e]==b for e in es))
        if cs:groups.setdefault(cs,q)
    acts=dict(enumerate(groups,200));gates=[[-a,*c] for a,cs in acts.items() for c in cs]
    with Solver(name='g4',bootstrap_with=gates) as s, Hitman(htype='sorted') as hit:
        while True:
            hs=hit.get() or []
            if not s.solve(assumptions=hs):break
            m=set(s.get_model());keep={a for a,cs in acts.items() if all(any(l in m for l in c) for c in cs)}
            for a in acts:
                if a not in keep and s.solve(assumptions=[*keep,a]):keep.add(a)
            assert len(keep)<len(acts);hit.hit(set(acts)-keep)
        assert len(hs)==2
        selected=((0,1,15,16),(1,3,9,16))
        assert all(v[e]==1 for e in combinations(selected[0],2) if e!=(1,16))
        assert all(v[e]==2 for e in combinations(selected[1],2) if e!=(1,16))
        print('Minimum:',len(hs))
        for a in hs:print(groups[acts[a]], [[('+' if l>0 else '-',list(v)[abs(l)-1]) for l in c] for c in acts[a]])

def check_all_cuts():
    rows=data();assert len(rows)==16
    for i,(sites,t) in enumerate(rows):
        w=16 if 16 in sites else 10  # W=d(P) at k=1/2.
        assert (w==10)==(i==2)
        for q,exceptions,b in [((0,1,15,w),((1,15),(1,w)),1),
                               ((1,3,9,w),((1,w),(9,w)),2)]:
            assert set(q)<=set(sites) and len(set(q))==4
            assert all(t[e]==b for e in combinations(sorted(q),2) if e not in exceptions)
        assert (t[1,15],t[1,w],t[9,w])==((0,2,1) if w==10 else (0,0,0))
    print('Both quartet patterns verified in all 16 cuts.')

if __name__=='__main__':run();check_all_cuts()
