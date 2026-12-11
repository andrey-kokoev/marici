"""Certify top signs by resolving short sign clauses, with no case tree."""
from itertools import combinations
from collections import defaultdict
from check_no_left_length_toggle import rows,pivot,name

def run(width):
    _,ns,t,c=rows()[6];assert (5,10) in c
    ids={e:i for i,e in enumerate(t,1)};target={ids[x,16]*s for x,s in ((5,-1),(8,-1),(9,1),(10,-1),(11,1))};proof={};by=defaultdict(list);bucket=defaultdict(list);cost={};done=set()
    def add(z,p,n):
        if z in cost and cost[z]<=n:return
        cost[z]=n;proof[z]=p;bucket[n].append(z)
    def four(q,s):
        es=[e for e in combinations(q,2) if e!=pivot];return None if any(t[e]==(1 if s==1 else 2) for e in es) else frozenset(s*ids[e] for e in es if not t[e])
    for q in combinations(ns,4):
        for s in (1,-1):
            z=four(q,s)
            if z is not None:add(z,(q,s),1)
    n=0;found=set()
    while bucket and found!=target:
        n=min(bucket)
        for z in bucket.pop(n):
            if z in done:continue
            if any(frozenset(sub) in done for i in range(1,len(z)) for sub in combinations(z,i)):continue
            done.add(z)
            if len(z)==1:found.update(z&target)
            for x in z:
                for y in by[-x]:
                    u=z.union(y)-{x,-x}
                    if (len(u)>width and min(len(z),len(y))>1) or u in done or any(-i in u for i in u):continue
                    assert u;add(u,(z,y,x),n+cost[y])
                by[x].append(z)
    used=set();ordered=[]
    def verify(z):
        if z in used:return
        p=proof[z];used.add(z)
        if len(p)==2:assert z==four(*p)
        else:
            a,b,x=p;verify(a);verify(b);assert x in a and -x in b and z==(a|b)-{x,-x}
        ordered.append(z)
    for x in sorted(found):verify(frozenset({x}))
    print(width,'targets',len(found),'sources',sum(len(proof[z])==2 for z in used),'joins',sum(len(proof[z])==3 for z in used),'largest source',max(map(len,used),default=0),flush=True)
    return found,ordered,proof

if __name__=='__main__':
    for w in (1,2):run(w)
    found,_,_=run(3);assert len(found)==5
