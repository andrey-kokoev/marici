"""Can independently chosen geometric cutoff rows give ANY [4,5] extension?"""
from itertools import combinations
from pysat.solvers import Solver
from check_color_selected_moves import trial,H,key,audit


def cutoffs(peak,y,q):
    dx,dy=(u-v for u,v in zip(y,H(q,y)))
    rows={frozenset(),frozenset(peak)}
    for score in (lambda a,b:a*a+b*b,lambda a,b:a*dx+b*dy,lambda a,b:a*dy-b*dx):
        vals={x:score(x[0]-y[0],x[1]-y[1]) for x in peak}
        for t in set(vals.values()):
            rows.add(frozenset(x for x in peak if vals[x]<=t))
            rows.add(frozenset(x for x in peak if vals[x]>=t))
    return rows

for side in (True,False):
    peak,old,_=trial(side)
    triangles=[set(t) for t in combinations(peak,3) if all(old[key(a,b)] for a,b in combinations(t,2))]
    for q in ((3,-4),(5,-4)):
        fresh=[H(q,x) for x in peak if H(q,x) not in peak];sites=peak+fresh
        ids={k:i for i,k in enumerate((key(a,b) for a,b in combinations(sites,2) if key(a,b) not in old),1)}
        clauses=set(); nextid=len(ids)+1; sizes=[]
        for y in fresh:
            rows=[s for s in cutoffs(peak,y,q) if not any(t<=s for t in triangles)]
            sizes.append(len(rows));choices=[]
            for s in rows:
                choices.append(nextid)
                for x in peak: clauses.add((-nextid,ids[key(x,y)]*(1 if x in s else -1)))
                nextid+=1
            clauses.add(tuple(choices))
        for n,c in ((4,True),(5,False)):
            for grp in combinations(sites,n):
                lits=[]
                for a,b in combinations(grp,2):
                    k=key(a,b)
                    if k in old:
                        if old[k]!=c:break
                    else:lits.append(ids[k]*(-1 if c else 1))
                else:clauses.add(tuple(lits))
        with Solver(name='cadical195',bootstrap_with=sorted(clauses)) as solver:
            sat=solver.solve()
            if sat:
                model=set(solver.get_model()); audit(sites,old|{k:v in model for k,v in ids.items()},4,5)
            print('side',side,'center',q,'valid cutoff counts',sizes,'SAT',sat,flush=True)
