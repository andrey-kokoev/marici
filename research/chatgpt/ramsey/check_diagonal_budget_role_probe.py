"""Project a budget-five switched row from the diagonal role columns. Old
unrecorded signs are variables, never filled from G. Refute partial records
by unit propagation, with one old-edge split. No order-30 graph formula."""
from itertools import combinations
from pysat.solvers import Solver
from check_diagonal_local_read import G,V,R,unknown,clauses
F=set.intersection(*G[24:]);var={**unknown,**{(i,28):len(unknown)+i+1 for i in V}};cs=[c for _,c in clauses];future=[]
for q in combinations(range(28),4):
    es=list(combinations(q+(28,),2))
    for b in (False,True):
        if all((j in G[i])==b for i,j in es if (i,j) not in var):future.append([(-1 if b else 1)*var[e] for e in es if e in var])
def prop(s,a):return s.propagate(assumptions=a)[0]
def masks(budget):return (set(d) for k in range(budget+1) for d in combinations(sorted(F),k))
def pins(d):return [var[i,28]*(-1 if i in d else 1) for i in sorted(F)]
def survives(s,a):return prop(s,a) and any(prop(s,a+[k*var[0,2]]) for k in (1,-1))
if __name__=='__main__':
    with Solver(name='g3',bootstrap_with=cs+future) as s:
        common=V.copy()
        for b in (25,26):
            short=[d for d in masks(5) if prop(s,pins(d)+[var[b,28]])];actual=[d for d in short if survives(s,pins(d)+[var[b,28]])];d,=actual;a=pins(d)+[var[b,28]];M={i for i in V if not prop(s,a+[var[i,28]])};common&=M
            print('switch',b,'before split',sorted(map(sorted,short)),'after',sorted(d),'guaranteed misses',sorted(M))
            with Solver(name='g3',bootstrap_with=cs+future) as witness:assert witness.solve(assumptions=a)
        print('common',sorted(common));near=common-G[18]-{18};assert 18 in R
    # Use a fresh solver, without learned clauses from the witness checks.
    with Solver(name='g3',bootstrap_with=cs+future) as s:
        short=[d for d in masks(4) if survives(s,pins(d))];print('first masks passing necessary tests',len(short),'meet 5/miss 18',all(5 not in d and 18 in d for d in short));assert short and all(5 not in d and 18 in d for d in short)
    with Solver(name='g3',bootstrap_with=cs) as s:
        pairs=[]
        for i,j in combinations(sorted(near-{5}),2):
            if (i,j) in unknown:
                v=unknown[i,j]
                def possible(lit):return prop(s,[lit]) and all(prop(s,[lit,u]) or prop(s,[lit,-u]) for u in unknown.values())
                f=possible(v);m=possible(-v);assert f!=m,(i,j,f,m);second=not f
            else:second=j not in G[i]
            if second:pairs.append((i,j))
        print('output',pairs)
