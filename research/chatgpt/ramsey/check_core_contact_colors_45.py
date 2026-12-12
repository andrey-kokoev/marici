"""Split only core-to-new signatures by two inherited contacts; keep the peak fixed."""
from itertools import combinations
from pysat.solvers import Solver
from check_marked_line_colors import signature
from check_color_selected_moves import trial,H,key,audit

for side in (True,False):
    peak,old,_=trial(side)
    for q in ((3,-4),(5,-4)):
        core={x for x in peak if H(q,x) in peak}
        sites=peak+[H(q,x) for x in peak if x not in core]
        ids={}; names={}
        for u,v in combinations(sites,2):
            k=key(u,v)
            if k in old: continue
            group=(signature(u,v),)
            if u in core and v not in peak:
                x=H(q,v); group+=(old[key(u,x)],old[key(H(q,u),x)])
            ids[k]=names.setdefault(group,len(names)+1)
        clauses=set(); witnesses={}
        for n,c in ((4,True),(5,False)):
            for s in combinations(sites,n):
                clause=set()
                for a,b in combinations(s,2):
                    k=key(a,b)
                    if k in old:
                        if old[k]!=c: break
                    else: clause.add((-1 if c else 1)*ids[k])
                else:
                    clause=tuple(sorted(clause)); clauses.add(clause)
                    if len(clause)==1:witnesses.setdefault(clause[0],s)
        with Solver(bootstrap_with=sorted(clauses)) as solver:
            sat=solver.solve()
            if sat:
                model=set(solver.get_model()); audit(sites,old|{k:v in model for k,v in ids.items()},4,5)
            conflict=[g for g,i in names.items() if i in witnesses and -i in witnesses]
            print('side',side,'center',q,'groups',len(names),'SAT',sat,'direct conflicts',conflict)
