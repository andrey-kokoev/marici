"""Enumerate bounded changes to Exoo42 with the root and both labeled sides fixed.
Bit i of a change set toggles cross edge E[i]. Clauses forbid mixed monochrome
fives. Fives through the root or within a single side cannot change.
"""
from itertools import combinations as K
from collections import Counter
from check_window_chain_45 import hit
from check_diagonal_double_twice import bad_cliques
from pysat.solvers import Solver
from pysat.card import CardEnc

V=range(1,43);H=[i for i in V if i!=26 and hit(i,26)];M=[i for i in V if i!=26 and i not in H];E=[(i,j) for i in H for j in M];I={e:k+1 for k,e in enumerate(E)}

def clauses():
    C=[]
    for b in [True,False]:
        for k in range(1,5):
            bs=[q for q in K(M,5-k) if all(hit(*e)==b for e in K(q,2))]
            for q in K(H,k):
                if all(hit(*e)==b for e in K(q,2)):
                    C.extend([I[i,j]*(1 if hit(i,j)==b else -1) for i in q for j in u] for u in bs)
    return C

def verify(flips):
    f={tuple(sorted(E[i-1])) for i in flips};g=[{j-1 for j in V if j!=i and (hit(i,j)^(tuple(sorted((i,j))) in f))} for i in V];assert next(bad_cliques(g,5),None) is None

def search(bound,budget):
    C=clauses();c=Counter();sets=[];n=len(E)
    if bound!=n:C+=CardEnc.atmost(list(range(1,n+1)),bound).clauses
    with Solver(name='cadical195',bootstrap_with=C) as s:
        s.set_phases([-v for v in range(1,n+1)])
        while True:
            s.conf_budget(budget);z=s.solve_limited()
            if z is not True:break
            f=frozenset(i for i in s.get_model() if 1<=i<=n);sets.append(f);c[len(f)]+=1
            s.add_clause([-i if i in f else i for i in range(1,n+1)])
    print('bound',bound,'terminal',z,'counts',sorted(c.items()),flush=True)
    if len(sets)<=100:
        for f in sorted(sets,key=lambda x:(len(x),sorted(x))):print(sorted(E[i-1] for i in f))
    return sets,z

def support(axis,k,budget):
    S=(H,M)[axis];n=len(E);tags=list(range(n+1,n+len(S)+1));d=I[33,32]
    C=clauses()+[[i for i in range(1,n+1) if i!=d]]+[[-i,tags[S.index(e[axis])]] for e,i in I.items()]
    with Solver(name='cadical195',bootstrap_with=C+CardEnc.atmost(tags,k).clauses) as s:
        s.conf_budget(budget);z=s.solve_limited();print('support axis',axis,'at most',k,'third completion',z,s.accum_stats()['conflicts'],flush=True)
        if z:verify({i for i in s.get_model() if 1<=i<=n})
    return z

if __name__=='__main__':
    import sys
    if sys.argv[1]=='--support':support(*map(int,sys.argv[2:]))
    else:
        sets,z=search(int(sys.argv[1]),int(sys.argv[2]));
        for f in sets:verify(f)
