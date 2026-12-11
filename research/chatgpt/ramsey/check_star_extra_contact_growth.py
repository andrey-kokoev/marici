"""Flip only 2--21 in the reconstructed 22. Check legality and ask whether
each version grows to 23 or 24 at [4,5], without a catalogue host."""
from itertools import combinations
from pysat.solvers import Solver
from check_six_spoke_row_origins import h
for first in (False,True):
    g=[s.copy() for s in h]
    if first:g[2].add(21);g[21].add(2)
    common=g[2]&g[21];print('2--21 first?',first,'common first neighbors',sorted(common),'first edges there',[(i,j) for i,j in combinations(sorted(common),2) if j in g[i]])
    for n in (22,23,24):
        ix={e:v for v,e in enumerate((e for e in combinations(range(n),2) if e[1]>=22),1)};cs=[]
        for k,b in [(4,True),(5,False)]:
            for q in combinations(range(n),k):
                es=list(combinations(q,2));
                if all((j in g[i])==b for i,j in es if j<22):cs.append([(-ix[e] if b else ix[e]) for e in es if e in ix])
        with Solver(name='cadical195',bootstrap_with=cs) as s:
            if n==23:
                num=0
                while s.solve():
                    num+=1;s.add_clause([-x for x in s.get_model()]);
                print('order 23 rows',num)
            else:
                ok=s.solve();print('order',n,'legal extension',ok)
                if ok and n>22:
                    z=set(s.get_model());out=[r.copy() for r in g]+[set() for _ in range(n-22)]
                    for (i,j),v in ix.items():
                        if v in z:out[i].add(j);out[j].add(i)
                    assert all(not all((j in out[i])==b for i,j in combinations(q,2)) for k,b in [(4,True),(5,False)] for q in combinations(range(n),k))
