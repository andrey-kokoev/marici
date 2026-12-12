"""Test one free color per NEW edge signature. Run with uv run --with python-sat."""
from itertools import combinations
from collections import Counter
from fractions import Fraction
from pysat.solvers import Solver
from check_marked_line_colors import signature
from check_color_selected_moves import trial, H, key, audit

for side in (True, False):
    peak,old,_=trial(side)
    mids=Counter(tuple(Fraction(a+b,2) for a,b in zip(x,y)) for x,y in combinations(peak,2))
    for q in sorted(q for q,n in mids.items() if q not in peak and n==5):
        sites=peak+[H(q,x) for x in peak if H(q,x) not in peak]
        names={}; ids={}
        for x,y in combinations(sites,2):
            k=key(x,y)
            if k not in old: ids[k]=names.setdefault(signature(x,y),len(names)+1)
        assert len(ids)==140
        clauses=set()
        for size,color in ((4,True),(5,False)):
            for group in combinations(sites,size):
                clause=set()
                for a,b in combinations(group,2):
                    k=key(a,b)
                    if k in old:
                        if old[k]!=color: break
                    else: clause.add((-1 if color else 1)*ids[k])
                else: clauses.add(tuple(sorted(clause)))
        with Solver(bootstrap_with=sorted(clauses)) as solver:
            sat=solver.solve()
            if sat:
                model=set(solver.get_model()); audit(sites,old|{k:v in model for k,v in ids.items()},4,5)
            units={s[0] for s in clauses if len(s)==1}
            print('side',side,'center',tuple(map(int,q)),'patterns',len(names),'SAT',sat,'directly conflicting patterns',sum(-v in units for v in units if v>0))
