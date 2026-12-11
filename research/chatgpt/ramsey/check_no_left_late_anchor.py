"""Find minimum last-site quartet sets for the two earlier signs in +-+."""
from check_no_left_reflected_matching import data,combinations,pivot,Solver
from pysat.examples.hitman import Hitman

def run():
    (ns,t),=[r for r in data() if tuple(r[1][1,j] for j in (10,11,14))==(1,2,1)]
    ids={e:j for j,e in enumerate(t,1)};base=[[ids[e]*(3-2*b)] for e,b in t.items() if b and e!=pivot];groups={};x,y=ids[1,15],ids[9,16]
    for q in combinations(ns,4):
        es=[e for e in combinations(q,2) if e!=pivot];cs=[]
        for b in (1,2):
            if not any(t[e]==b for e in es):cs.append([ids[e]*(3-2*b) for e in es if not t[e]])
        if 17 not in q:base.extend(cs)
        elif cs:groups[q]=cs
    acts={j:q for j,q in enumerate(groups,200)};gates=[[-a,*c] for a,q in acts.items() for c in groups[q]]
    with Solver(name='g4',bootstrap_with=base) as s:
        print('before new quartets',[(a,b) for a in (1,-1) for b in (1,-1) if s.solve(assumptions=[a*x,b*y])]);assert s.solve()
        for e,b in [((1,16),1),((2,16),1),((8,15),-1)]:assert not s.solve(assumptions=[-x,-b*ids[e]])
        assert not s.solve(assumptions=[x,-y])
    chosen=[(0,2,5,17),(0,2,14,17),(3,5,14,17),(2,3,8,17),(1,8,15,17),(1,2,16,17)]
    with Solver(name='g4',bootstrap_with=base+[c for q in chosen for c in groups[q]]) as s:
        assert s.solve() and not s.solve(assumptions=[-x]) and not s.solve(assumptions=[-y])
    for bad in ([-x],[-y],[-x,-y]):
        with Solver(name='g4',bootstrap_with=base+[bad]+gates) as s, Hitman(htype='sorted') as hit:
            assert not s.solve(assumptions=list(acts))
            while True:
                hs=hit.get() or []
                if not s.solve(assumptions=hs):break
                m=set(s.get_model());keep={a for a,q in acts.items() if all(any(l in m for l in c) for c in groups[q])};assert set(hs)<=keep
                for a in acts:
                    if a not in keep and s.solve(assumptions=[*keep,a]):keep.add(a)
                hit.hit(set(acts)-keep)
            assert len(hs)==6
            print(bad,'minimum',len(hs),[(acts[a],groups[acts[a]]) for a in hs]);print('edges', {j:e for e,j in ids.items() if any(abs(l)==j for a in hs for c in groups[acts[a]] for l in c)})
if __name__=='__main__':run()
