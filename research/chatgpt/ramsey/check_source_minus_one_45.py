"""Copy each source's old Y neighborhood minus one member. SAT allows every deletion."""
from itertools import combinations
from pysat.solvers import Solver
from check_color_selected_moves import trial,H,key,audit

for side in (True,False):
    peak,old,_=trial(side)
    for q in ((3,-4),(5,-4)):
        src=[x for x in peak if H(q,x) not in peak]; ys=[H(q,x) for x in src]; sites=peak+ys
        ids={k:i for i,k in enumerate((key(a,b) for a,b in combinations(sites,2) if key(a,b) not in old),1)}
        cs=[];near=[]
        for x,y in zip(src,ys):
            nbr=[u for u in peak if old.get(key(u,x),False)]
            assert len(nbr)==8
            row=[ids[key(y,u)] for u in nbr];cs.append([-v for v in row]);cs.extend([a,b] for a,b in combinations(row,2))
            cs.extend([-ids[key(y,u)]] for u in peak if u not in nbr)
            def dist(u):return sum((a-b)**2 for a,b in zip(y,u))
            near.extend(ids[key(y,u)] for u in nbr if dist(u)>min(map(dist,nbr)))
        for n,c in ((4,True),(5,False)):
            for s in combinations(sites,n):
                lits=[]
                for a,b in combinations(s,2):
                    k=key(a,b)
                    if k in old:
                        if old[k]!=c:break
                    else:lits.append(ids[k]*(-1 if c else 1))
                else:cs.append(lits)
        with Solver(bootstrap_with=cs) as solver:
            for tag,assume in [('nearest',near),('any',[])]:
                sat=solver.solve(assumptions=assume)
                if sat:
                    model=set(solver.get_model());audit(sites,old|{k:v in model for k,v in ids.items()},4,5)
                print(side,q,tag,sat)
