"""Trace one hypothetical outer row through actual diagonal prefixes. No
finish graph. Drop every clause using either disputed link to vertex 19.
A clause lists one old first triangle to miss or one old second four to hit."""
from check_finish_seat_necessity import parent
from itertools import combinations as K,product
from pysat.solvers import Solver

g=parent((4,4));T=(2,14,16)
def clauses(n):
    return [(q,b) for k,b in [(3,True),(4,False)] for q in K(range(n),k) if not (19 in q and (6 in q or 14 in q)) and all((j in g[i])==b for i,j in K(q,2))]
def cn(q,b):return [(-1 if b else 1)*(i+1) for i in q]
for n in (17,18,19,20):
    a=[14]+([19] if n>=19 else [])+([-20] if n>=20 else []);cs=[cn(*p) for p in clauses(n)]
    with Solver(name='cadical195',bootstrap_with=cs) as s:
        pats=[bs for bs in product((0,1),repeat=3) if s.solve(assumptions=a+[(i+1)*(2*b-1) for i,b in zip(T,bs)])];print('order',n,'possible triple patterns',pats)
cs=clauses(20);top=21
# Three linked contradiction chains. Each old triangle/four forces its last
# undecided sign, or conflicts if every sign is already the wrong one.
proved={13:True,18:True,19:False}
for i,chain in [(2,[(2,3,13),(2,4,18),(2,9,13),(2,12,13),(4,11,12,19),(9,12,15,19),(2,6,15),(11,15,16),(11,15,17),(3,6,16,17)]),(16,[(1,13,16),(9,13,16),(1,9,15,19),(1,9,17,19),(4,15,16),(11,15,17),(12,13,17),(4,11,12,19)]),(14,[(2,16,17,19),(8,14,17),(12,14,17),(14,15,17),(8,12,15,19)])]:
    z={**proved,i:True}
    for j,q in enumerate(chain):
        b=len(q)==3;assert (q,b) in cs and all(z[v]==b for v in q if v in z);rest=set(q)-z.keys()
        if j==len(chain)-1:assert not rest
        else:v,=rest;z[v]=not b
    proved[i]=False
with Solver(name='cadical195',bootstrap_with=[[-(top+k),*cn(*p)] for k,p in enumerate(cs)]) as s:
    for i in T:
        a=[14,19,-20,i+1];tags=list(range(top,top+len(cs)));assert not s.solve(assumptions=a+tags);core=sorted(t for t in s.get_core() if t>=top)
        for t in core.copy():
            if t in core and not s.solve(assumptions=a+[u for u in core if u!=t]):core=sorted(u for u in s.get_core() if u>=top)
        print('contradiction if meet',i,[(cs[t-top]) for t in core])
