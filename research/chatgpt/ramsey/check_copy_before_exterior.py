"""Replay the old-contact deductions before any exterior defaults are made.
Audit only: compare the actual first link with leaving it open or pinning it second."""
from check_mate_batch_symmetry import g,H,p,orig
from check_source_boundary_write import constraints,reduce_units,exterior_path,inherited_tip
from itertools import combinations
n=len(g);N=g[p];source=0;tip=inherited_tip(g,set(range(8)));preferred={tip}|(exterior_path(g,H)&g[tip]);old={e:e[1] in g[e[0]] for e in combinations(range(n),2)}
for pin in (True,None,False):
    F={**old,(p,n):True,**{(i,n):i in g[source] for i in N if i!=1}}
    if pin is not None:F[1,n]=pin
    clauses=constraints(range(n+1),F);z,_=reduce_units(clauses,{});assert z is not None;hits=set();bad=[]
    for cl,w in clauses:
        if any(z.get(e)==b for e,b in cl):continue
        rem=[(e,b) for e,b in cl if e not in z]
        if all(b for e,b in rem):
            opts=[e for e,b in rem if e[0] in preferred]
            if len(opts)==1:hits.add(opts[0])
            else:bad.append((w,[e[0] for e,b in rem]))
    r={i for i in range(n) if F.get((i,n),z.get((i,n),(i,n) in hits))};print('pin',pin,'preferred',sorted(preferred),'units',sorted(z.items()),'hits',sorted(hits),'unresolved positive clauses without unique preferred contact',bad,'row if complete',None if bad else sorted(r));
    if pin is True:assert r==orig[2]
