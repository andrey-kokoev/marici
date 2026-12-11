"""One binomial transition kernel for K_{p,q} plus r independent isolates.
Parent input to transfer is just (p,q,r). Sides are typed; no side-swap divisor.
Test pattern in processing order: the positive pair is 0--2.
"""
from collections import Counter
from itertools import product
from math import comb,prod
from ramsey_mixed_rectangle_kernel import direct

Q=(4,0,1,0)

def legal(c,d,a,edges,ind):
    # c[i][m] counts old vertices in part i with contact pattern m on d new labels.
    for i,row in enumerate(c):
        for m,k in enumerate(row):
            if k and m&5==5:return False # old vertex touches both positive endpoints
    used=[sum(1<<j for j in range(d) if any(k and m&1<<j for m,k in enumerate(row))) for row in c]
    if any(used[i]&used[j] for i,j in edges):return False
    for J in range(1<<d):
        if J&5==5:continue
        b=[sum(k for m,k in enumerate(row) if not(m&J)) for row in c]
        if J.bit_count()+max(sum(b[i] for i in P) for P in ind)>a:return False
    return True

def successors(c,d,a,edges,ind):
    b=1<<d;cells=[(i,m,k) for i,row in enumerate(c) for m,k in enumerate(row) if k];out={}
    for hits in product(*(range(k+1) for _,_,k in cells)):
        t=[[0]*(2*b) for _ in c]
        for (i,m,k),x in zip(cells,hits):t[i][m]=k-x;t[i][m+b]=x
        t=tuple(map(tuple,t))
        if legal(t,d+1,a,edges,ind):out[t]=prod(comb(k,x) for (_,_,k),x in zip(cells,hits))
    return out

def transfer(sizes,edges):
    ind=[tuple(i for i in range(len(sizes)) if M>>i&1) for M in range(1<<len(sizes)) if all(not (M>>i&1 and M>>j&1) for i,j in edges)]
    a=max(sum(sizes[i] for i in P) for P in ind)
    cur={tuple((k,) for k in sizes):1};mass=[];tables=[]
    for d in range(4):
        T={s:successors(s,d,a,edges,ind) for s in cur};nxt=Counter()
        for s,w in cur.items():
            for t,k in T[s].items():nxt[t]+=w*k
        cur=nxt;mass.append(sum(cur.values()));tables.append(T)
    return tables,mass

def verify(sizes,edges,tables):
    parts=[range(sum(sizes[:i]),sum(sizes[:i+1])) for i in range(len(sizes))];masks=[sum(1<<v for v in vs) for vs in parts];g=tuple(sum(masks[j] for j in range(len(parts)) if (min(i,j),max(i,j)) in edges) for i,vs in enumerate(parts) for _ in vs)
    def state(word):return tuple(tuple(Counter(sum((s>>v&1)<<i for i,s in enumerate(word)) for v in vs)[m] for m in range(1<<len(word))) for vs in parts)
    prev=Counter({state(()):1})
    for d,T in enumerate(tables,1):
        words=direct(g,tuple(v&((1<<d)-1) for v in Q[:d]));cts=Counter(state(w) for w in words)
        # Dropping the newest bit recovers exactly one parent state.
        ref={s:Counter() for s in prev}
        for t,v in cts.items():
            mid=1<<(d-1);s=tuple(tuple(row[m]+row[m+mid] for m in range(mid)) for row in t)
            k,rem=divmod(v,prev[s]);assert not rem;ref[s][t]=k
        assert ref==T;prev=cts

if __name__=='__main__':
    for sz,edges in [((3,1,1),[(0,1)]),((3,2,1),[(0,1)]),((2,2,2),[(0,1)]),((2,1,2,1),[(0,1),(1,2),(2,3)])]:
        T,mass=transfer(sz,edges);verify(sz,edges,T);print(sz,edges,mass,flush=True)
