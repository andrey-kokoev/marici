"""Test which top columns need separate seed choices for the two source mirrors."""
from itertools import combinations,product
from pysat.solvers import Solver
from check_no_left_top_signs import data,pivot


def feasible(rows,split):
    ids={};cs=[];choices={}
    def var(k):return ids.setdefault(k,len(ids)+1)
    for i,(ns,t) in enumerate(rows):
        star=tuple(t[1,k]==1 for k in (10,11,14))
        for (x,j),v in t.items():
            if not v and x<5 and j>=15:v=t[0,x] if j==15 else 1 if j==17 and not all(star) else 3-t[0,x]
            if v:cs.append([var((i,x,j))*(1 if v==1 else -1)])
        for q in combinations(ns,4):
            vs=[var((i,*e)) for e in combinations(q,2) if e!=pivot];cs.extend((vs,[-z for z in vs]))
        for j,b in product(range(15,18),(1,2)):
            key=star,j,b;opts=choices.setdefault(key,{})
            for k,op in product(range(5),range(4)):
                h=opts.setdefault((k,op),var(('op',key,k,op)))
                for x in ns:
                    if x//5!=b or t.get((x,j))!=0:continue
                    v=t[k,x];z=(v,3-v,1,2)[op];cs.append([-h] if not v and op<2 else [-h,var((i,x,j))*(1 if z==1 else -1)])
    for (s,j,b),opts in choices.items():
        cs.append(list(opts.values()))
        if b==1 and j not in split:
            for (k,_),h in opts.items():cs.append([-h]+[z for (l,_),z in choices[s,j,2].items() if l==k])
    with Solver(name='g4',bootstrap_with=cs) as sat:
        if not sat.solve():return False
        model=set(sat.get_model())
    # Reconstruct one deterministic policy; verify actual signs, not SAT literals.
    rules={}
    for (s,j,b),opts in choices.items():
        rules[s,j,b]=next((k,op) for (k,op),h in opts.items() if h in model and (b==1 or j in split or k==rules[s,j,1][0]))
    for ns,t in rows:
        s=tuple(t[1,k]==1 for k in (10,11,14));out=t.copy()
        for (x,j),v in t.items():
            if v or (x,j)==pivot:continue
            if x<5:z=t[0,x] if j==15 else 1 if j==17 and not all(s) else 3-t[0,x]
            else:
                k,op=rules[s,j,x//5];v=t[k,x];assert op>=2 or v;z=(v,3-v,1,2)[op]
            out[x,j]=z
        for q in combinations(ns,4):assert {out[e] for e in combinations(q,2) if e!=pivot}=={1,2}
    return True

if __name__=='__main__':
    rs=data()
    for n in range(4):
        for split in combinations(range(15,18),n):print(split,feasible(rs,split),flush=True)
    for i,r in enumerate(rs):print(i,tuple(r[1][1,k] for k in (10,11,14)),[j for j in range(15,18) if feasible([r],(j,))])
