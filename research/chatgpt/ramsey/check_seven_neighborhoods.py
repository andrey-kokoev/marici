"""One-site neighborhoods in Paley(17), and joint completions of seven catalogue rows."""
from itertools import combinations
from collections import Counter
from pysat.solvers import Solver
from check_24_peak_embedding import m,edge,squares

tri=[sum(1<<i for i in t) for t in combinations(range(17),3)
     if all((a-b)%17 in squares for a,b in combinations(t,2))]
valid=bytearray([1])*(1<<17)
for t in tri:
    free=((1<<17)-1)^t; s=free
    while True:
        valid[t|s]=0
        if not s:break
        s=(s-1)&free
print('one-site sizes',sorted(Counter(i.bit_count() for i,v in enumerate(valid) if v).items()))
new=sorted(set(range(24))-set(m)); rows=[]
for v in new:
    mask=sum(1<<i for i,u in enumerate(m) if edge(u,v)); assert valid[mask];rows.append(mask)
print('ordered catalogue rows (vertex, old Y labels)',[(v,[i for i in range(17) if mask>>i&1]) for v,mask in zip(new,rows)])
ids={k:i for i,k in enumerate(combinations(new,2),1)}; clauses=set()
for n,c in ((4,True),(5,False)):
    for grp in combinations(range(24),n):
        lits=[]
        for a,b in combinations(grp,2):
            if (a,b) in ids:lits.append((-1 if c else 1)*ids[a,b])
            elif edge(a,b)!=c:break
        else:clauses.add(tuple(sorted(lits)))
with Solver(bootstrap_with=sorted(clauses)) as solver:
    count=0; possible=set()
    for model in solver.enum_models():
        count+=1;possible.update(model)
    print('joint completions',count,'variable edges',[k for k,i in ids.items() if {i,-i}<=possible])
