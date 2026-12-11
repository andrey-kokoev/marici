"""Search the shared pre-T signs after naming the coincident site W at k=1/2."""
from check_no_left_reflected_matching import data,combinations,pivot,Solver
from pysat.examples.hitman import Hitman


def search(rows):
    ns=sorted(set.intersection(*(set(n) for n,t in rows)));es=list(combinations(ns,2));ids={e:i for i,e in enumerate(es,1)}
    v={e:next(iter(z)) if len(z:={t[e] for n,t in rows})==1 else 0 for e in es};assert not v[9,16];v[9,16]=2
    groups={}
    for q in combinations(ns,4):
        pairs=[e for e in combinations(q,2) if e!=pivot];cs=tuple(tuple(ids[e]*(3-2*b) for e in pairs if not v[e]) for b in (1,2) if not any(v[e]==b for e in pairs))
        if cs:groups.setdefault(cs,q)
    acts=dict(enumerate(groups,200));gates=[[-a,*c] for a,cs in acts.items() for c in cs]
    with Solver(name='g4',bootstrap_with=gates) as s, Hitman(htype='sorted') as hit:
        if s.solve(assumptions=list(acts)):print('Common signs insufficient');return
        while True:
            hs=hit.get() or []
            if not s.solve(assumptions=hs):break
            m=set(s.get_model());keep={a for a,cs in acts.items() if all(any(l in m for l in c) for c in cs)}
            for a in acts:
                if a not in keep and s.solve(assumptions=[*keep,a]):keep.add(a)
            hit.hit(set(acts)-keep)
        print('minimum',len(hs));
        for a in hs:print(groups[acts[a]], [[('+' if l>0 else '-',es[abs(l)-1]) for l in c] for c in acts[a]])


def run():
    rows=[]
    for n,t in data():
        if t[1,11]!=1 or t[1,14]!=1:continue
        remap=lambda i:16 if 16 not in n and i==10 else i
        rows.append(([remap(i) for i in n if i<=16],{tuple(sorted(map(remap,e))):v for e,v in t.items() if max(e)<=16}))
    assert len(rows)==12;search(rows);search([r for r in rows if 10 in r[0]])

if __name__=='__main__':run()
