"""Replace all links incident to old roles 10,11. Keep the other 22 vertices
of the finished [4,5] graph fixed. Re-select chart and run the writer, never
use a proposed new row as input to it. Optionally enforce [3,5] at order 13."""
from itertools import combinations as K
from collections import Counter
from pysat.solvers import Solver
from check_marked_round_trip import round_trip
from check_pivot_reservation_write import select,write_batch
_,_,base=round_trip((3,5),return_states=True);A=set(range(8));V=range(24);edges=list(K(V,2));var={e:i for i,e in enumerate((e for e in edges if {10,11}.intersection(e)),1)};old=lambda e:e[1] in base[e[0]]
clauses=[]
for k,col in ((4,True),(5,False)):
    for q in K(V,k):
        E=list(K(q,2))
        if all(old(e)==col for e in E if e not in var):clauses.append([(-1 if col else 1)*var[e] for e in E if e in var])
parent=lambda G:[r&set(range(19)) for r in G[:19]]
chart=select(parent(base));early=(base[10]^base[11])&A;stats=Counter();examples={}
with Solver(name='cadical195',bootstrap_with=clauses) as s:
    while s.solve():
        model=s.get_model();s.add_clause([-x for x in model]);on=set(model);g=[set() for _ in V]
        for e in edges:
            if (var[e] in on if e in var else old(e)):i,j=e;g[i].add(j);g[j].add(i)
        stats['legal 24']+=1;d=(g[10]^g[11])&A
        if d==early:continue
        stats['changed early']+=1;P=parent(g)
        try:c=select(P)
        except (ValueError,AssertionError):continue
        if c!=chart:continue
        stats['same chart changed early']+=1
        try:_,m,_=write_batch(P)
        except (ValueError,AssertionError):continue
        late={i for i in A if m[i,20]!=m[i,21]};source=not any(all(j in g[i] for i,j in K(q,2)) for q in K(range(13),3));intact=all((j in g[i])==old((i,j)) for i,j in K(range(13),2));key=('writer',source,tuple(sorted(d)),tuple(sorted(late)));stats[key]+=1
        changed=[e for e in K(range(19),2) if (e[1] in P[e[0]])!=old(e)];cost=len(changed);examples[key]=min(examples.get(key,(100,[])),(cost,changed));
print('counts',stats,'example changes',examples)
