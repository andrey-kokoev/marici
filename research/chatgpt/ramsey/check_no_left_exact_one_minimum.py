"""Find a smallest common four-site contradiction under the two-positive assumption."""
from check_no_left_top_signs import data,combinations,pivot
from pysat.solvers import Solver
from pysat.examples.hitman import Hitman

def run(joint=False):
    cuts=[(ns,t) for ns,t in data() if all(t[1,j]==1 for j in (10,11,14))];ns=sorted(set.intersection(*(set(n) for n,t in cuts)));v={e:next(iter(z)) if len(z:=set(t[e] for n,t in cuts))==1 else 0 for e in combinations(ns,2)};ids={e:j for j,e in enumerate(v,1)}
    # Both negative immediately contradict this quartet.
    pair=((11,17),(14,17));assert all(v[e]==2 for e in combinations((0,11,14,17),2) if e not in pair)
    if not joint:v.update(dict.fromkeys(pair,1))
    equal=[[-ids[pair[0]],ids[pair[1]]],[ids[pair[0]],-ids[pair[1]]]] if joint else [];rows={}
    for q in combinations(ns,4):
        es=[e for e in combinations(q,2) if e!=pivot];cs=[]
        for b in (1,2):
            if not any(v[e]==b for e in es):cs.append(tuple(ids[e]*(3-2*b) for e in es if not v[e]))
        if cs:rows.setdefault(tuple(cs),q)
    groups=list(rows);acts=[200+i for i in range(len(groups))];g=dict(zip(acts,groups));
    with Solver(name='g4',bootstrap_with=equal+[[-a,*c] for a in acts for c in g[a]]) as s, Hitman(htype='sorted') as hit:
        while True:
            hs=hit.get() or [];assert set(hs)<=set(acts)
            if not s.solve(assumptions=hs):break
            # Grow a satisfiable subset. Every proof must contain a group outside it.
            keep=set(hs);m=set(s.get_model());keep.update(a for a in acts if all(any(l in m for l in c) for c in g[a]))
            for a in acts:
                if a not in keep and s.solve(assumptions=[*keep,a]):keep.add(a)
            hit.hit(set(acts)-keep)
        assert len(hs)==(10 if joint else 9);print('Minimum for',('equal signs' if joint else 'two positive signs'),len(hs));
        for a in hs:print(rows[g[a]],[[('+' if x>0 else '-',list(v)[abs(x)-1]) for x in c] for c in g[a]])
if __name__=='__main__':run();run(joint=True)
