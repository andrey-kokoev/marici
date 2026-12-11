"""Relax unobserved prefix signs to test the source of the split-column obstruction."""
from itertools import product,combinations
from pysat.solvers import Solver
from check_no_left_top_signs import data,pivot
from check_no_left_length_toggle import rows as observations


def solve(ns,t,obs,relax,seed_rule,split,columns=(15,16,17)):
    ids={};cs=[]
    def var(k):return ids.setdefault(k,len(ids)+1)
    star=[t[1,j]==1 for j in (10,11,14)]
    for (x,j),v in t.items():
        if (x,j)==pivot:continue
        if j<15 and not obs[x,j] and relax(x,j):continue
        if not v and x<5 and j>=15 and seed_rule:v=t[0,x] if j==15 else 1 if j==17 and not all(star) else 3-t[0,x]
        if v:cs.append([var((x,j))*(1 if v==1 else -1)])
    for q in combinations(ns,4):
        vs=[var(e) for e in combinations(q,2) if e!=pivot];cs.extend((vs,[-v for v in vs]))
    for j in columns:
        seeds={}
        for b in (1,2):
            choices=[]
            for k,op in product(range(5),range(4)):
                h=var((j,b,k,op));choices.append(h);z=seeds.setdefault((b,k),var(('seed',j,b,k)));cs.append([-h,z])
                for x in ns:
                    if x//5!=b or t.get((x,j))!=0:continue
                    y=var((x,j));a=var((k,x))
                    if op>=2:cs.append([-h,y if op==2 else -y])
                    elif (k,x)==pivot:cs.append([-h])
                    else:
                        s=a if op==0 else -a;cs.extend(([-h,-s,y],[-h,s,-y]))
            cs.append(choices)
        if j not in split:
            for k,l in product(range(5),repeat=2):
                if k!=l:cs.append([-seeds[1,k],-seeds[2,l]])
    with Solver(name='g4',bootstrap_with=cs) as sat:return sat.solve()

if __name__=='__main__':
    rs=data();ob=observations()
    for j in (15,16,17):
        failures=[i for i,((ns,t),(_,_,o,_)) in enumerate(zip(rs,ob,strict=True)) if not solve(ns,t,o,lambda x,j:True,False,(),(j,))];print('one shared column, observations only',j,failures,flush=True)
    for label,relax in [('cross',lambda x,j:5<=x<10<=j),('except star',lambda x,j:not(x==1 and j in (10,11,14)))]:
        for seed in (True,False):
            failed=[]
            for i,((ns,t),(_,ns2,o,_)) in enumerate(zip(rs,ob,strict=True)):
                assert ns==ns2 and all(not v or t[e]==v for e,v in o.items())
                if not solve(ns,t,o,relax,seed,(15,17)):failed.append(i)
            print(label,'seed rule fixed',seed,'failed',failed,flush=True)
