"""Partial labelled R(3,5) data only. No completed graph, uniqueness theorem or cyclic order in clauses."""
from itertools import combinations
from pysat.solvers import Glucose4
V=range(13);v,u,a,b,c,q,t=range(7);E={ij:k for k,ij in enumerate(combinations(V,2),1)}
def e(i,j):return E[tuple(sorted((i,j)))]
# A relation is present iff its variable is true.
base=[[-e(i,j),-e(i,k),-e(j,k)] for i,j,k in combinations(V,3)] + [[e(i,j) for i,j in combinations(S,2)] for S in combinations(V,5)]
patch=[e(v,x) for x in [u,a,b,c]]+[e(u,q),e(q,c),e(t,b)]
def solve(extra):
 with Glucose4(bootstrap_with=base+[[x] for x in patch]+extra) as s:return s.solve()
def no_square(w):return [[-e(u,x),-e(w,x)] for x in V if x not in (u,v,w)]
def can_turn(w,F):return any(solve(F+[[e(u,x)],[e(w,x)]]) for x in V if x not in (u,v,w))
for sign in (0,-1,1):
 F=[[sign*e(u,t)]] if sign else [];assert solve(F)
 data=[(solve(F+no_square(w)),can_turn(w,F)) for w in [a,b,c]]
 print('u-t',sign,'(possible straight, possible turn)',data)
 if sign==0:assert all(data[i]==(True,True) for i in (0,1))
 if sign==1:assert data==[(True,False),(False,True),(False,True)]
# Explicit pre-reveal completions. Verify their legality and straight readout without SAT.
for w,other in ((a,b),(b,a)):
 with Glucose4(bootstrap_with=base+[[x] for x in patch]+no_square(w)) as s:
    assert s.solve();pos={k for k in s.get_model() if k>0};links=lambda i,j:e(i,j) in pos
    assert all(not all(links(i,j) for i,j in combinations(Q,2)) for Q in combinations(V,3))
    assert all(any(links(i,j) for i,j in combinations(Q,2)) for Q in combinations(V,5))
    common=lambda z:[x for x in V if x not in (u,z) and links(u,x) and links(z,x)]
    assert common(w)==[v] and len(common(other))>1
    print('witness straight',w,'edge mask (lexicographic pairs, low bit first):',hex(sum(1<<(k-1) for k in pos)))
# Read known positive incidence only, never interpret an unexposed pair as known absent.
for shown in (patch,patch+[e(u,t)]):
 counts=[sum(e(u,x) in shown and e(w,x) in shown for x in V if x not in (u,w)) for w in (a,b,c)];print('visible overlap lower bounds',counts)
