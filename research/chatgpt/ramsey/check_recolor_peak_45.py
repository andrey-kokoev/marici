"""Hold eight-site edges fixed, free peak writes, tie final writes by signature."""
from itertools import combinations
from pysat.solvers import Solver
from check_marked_line_colors import signature
from check_color_selected_moves import trial,H,key,audit

for side in (True,False):
    peak,old,_=trial(side); eight=peak[:8]
    fixed={key(x,y):old[key(x,y)] for x,y in combinations(eight,2)}
    for q in ((3,-4),(5,-4)):
        sites=peak+[H(q,x) for x in peak if H(q,x) not in peak]
        ids={}; names={}
        for x,y in combinations(sites,2):
            k=key(x,y)
            if k not in fixed:
                group=k if x in peak and y in peak else signature(x,y)
                ids[k]=names.setdefault(group,len(names)+1)
        clauses=set()
        # No Y four anywhere; no N four in the peak; no N five anywhere.
        for xs,n,c in ((sites,4,True),(peak,4,False),(sites,5,False)):
            for s in combinations(xs,n):
                clause=set()
                for a,b in combinations(s,2):
                    k=key(a,b)
                    if k in fixed:
                        if fixed[k]!=c: break
                    else: clause.add((-1 if c else 1)*ids[k])
                else: clauses.add(tuple(sorted(clause)))
        with Solver(name='cadical195',bootstrap_with=sorted(clauses)) as solver:
            sat=solver.solve()
            if sat:
                model=set(solver.get_model()); colors=fixed|{k:v in model for k,v in ids.items()}
                audit(sites,colors,4,5); audit(peak,{k:v for k,v in colors.items() if k<=set(peak)},4,4)
            print('side',side,'center',q,'vars',len(names),'sat',sat,flush=True)
