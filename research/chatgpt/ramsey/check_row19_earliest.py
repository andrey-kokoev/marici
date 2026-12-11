"""Which earlier vertices and incident marks suffice to deduce the spoke side
of row 19? Retained vertices need not follow the numerical order."""
from itertools import combinations
from pysat.solvers import Solver
from check_six_spoke_row_origins import h,V
v=19;extra=sorted(set(range(22))-V-{v});target=h[v]&V
# A blocking clause asks for any legal row that differs at the spoke.
block=[-(i+1) if i in target else i+1 for i in sorted(V)]
qcs=[(set(q)-V,[(i+1)*(-1 if b else 1) for i in q]) for k,b in [(3,True),(4,False)] for q in combinations(sorted(V|set(extra)),k) if all((j in h[i])==b for i,j in combinations(q,2))]
def subs(S):
    for k in range(len(S)+1):yield from combinations(sorted(S),k)
forcing={};near={}
for S in subs(extra):
    avail=set(S);clauses=[c for needed,c in qcs if needed<=avail];pins={i:(i+1)*(1 if i in h[v] else -1) for i in S}
    with Solver(name='cadical195',bootstrap_with=clauses+[block]) as sol:
        if sol.solve(assumptions=list(pins.values())):continue
        minimal=[]
        for P in subs(S):
            if any(p<=set(P) for p in minimal):continue
            if not sol.solve(assumptions=[pins[i] for i in P]):minimal.append(set(P))
        forcing[S]=minimal
for C,label in [(set(range(13,16)),'prefix 16 kept'),(set(),'spoke only required')]:
    choices=[s for s in forcing if C<=set(s)];n=min(map(len,choices));print(label,'smallest added sets',[(s,forcing[s]) for s in choices if len(s)==n]);print('all inclusion-minimal', [s for s in choices if not any(set(t)<set(s) for t in choices)])
print('using all eight; minimal pins',forcing[tuple(extra)])
