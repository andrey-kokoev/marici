"""Test whether every legal completion permits a one-pair move.
A locked missing pair has four sites with the other five pairs of one sign.
A locked completion has such a witness for every missing pair.
"""
from itertools import combinations
from pysat.solvers import Solver
from check_cut_germs import read


def locked(xs,t):
    edges=list(combinations(range(len(xs)),2));ids={e:i for i,e in enumerate(edges,1)}
    clauses=[[i if t[e]==1 else -i] for e,i in ids.items() if t[e]]
    assert 3 not in t.values(); nxt=len(edges); guards={e:[] for e in edges if not t[e]}
    for f in combinations(range(len(xs)),4):
        es=list(combinations(f,2));row=[ids[e] for e in es];clauses.extend((row,[-i for i in row]))
        for e in es:
            if e not in guards:continue
            for c in (1,2):
                if any(t[z] not in (0,c) for z in es if z!=e):continue
                nxt+=1;guards[e].append(nxt)
                for z in es:
                    if z!=e:clauses.append([-nxt,ids[z] if c==1 else -ids[z]])
    clauses.extend(guards.values())
    with Solver(name='g4',bootstrap_with=clauses) as s:
        if not s.solve():return None
        m=set(s.get_model());return {e:1 if i in m else 2 for e,i in ids.items()}

if __name__=='__main__':
    for n in (1,2,3):
        for hs in combinations(range(4),n):
            xs,t=read(0,hinges=hs);m=locked(xs,t);print(hs,m is not None,flush=True)
