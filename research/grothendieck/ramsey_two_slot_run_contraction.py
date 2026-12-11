"""Contract the second support T on a path. No named T or pair list in contract().
State: completed surviving run lengths and length of the run touching the cut, for
P-T and P-(S union T); one bit prevents consecutive sites of T. At output the
linear polynomial coefficients alone recover the exterior nonvanishing test.
"""
from collections import Counter,defaultdict
from functools import lru_cache
from ramsey_rebase_deletion_deck import add,Source,extend

@lru_cache(None)
def runpoly(n):return (1,) if n==0 else (1,1) if n==1 else add(runpoly(n-1),runpoly(n-2))
@lru_cache(None)
def poly(runs):
    p=(1,)
    for r in runs:
        q=runpoly(r);v=[0]*(len(p)+len(q)-1)
        for i,x in enumerate(p):
            for j,y in enumerate(q):v[i+j]+=x*y
        p=tuple(v)
    return p

def close(r,k):return tuple(sorted(r+(k,))) if k else r

def update(r,k,deleted):return (close(r,k),0) if deleted else (r,k+1)

def contract(n,S):
    d={((),0,(),0,0):1};peak=1;ops=0
    for i in range(n):
        nxt=Counter()
        for (r,k,u,l,prev),w in d.items():
            for take in range(2-prev):
                ops+=1;nxt[(*update(r,k,take),*update(u,l,take or (S>>i&1)),take)]+=w
        d=nxt;peak=max(peak,len(d))
    joint=Counter()
    for (r,k,u,l,_),w in d.items():joint[poly(close(r,k)),poly(close(u,l))]+=w
    deck=Counter();size=lambda p:p[1] if len(p)>1 else 0
    for (p,q),w in joint.items():
        t=n-size(p);deck[t,add(p,q)]+=w
        if size(p)-size(q)==S.bit_count():deck[t+1,p]+=w
    return deck,(peak,len(joint),ops,len(d))

def audit(n):
    g=tuple(sum(1<<j for j in range(n) if abs(i-j)==1) for i in range(n));src=Source(g);I=src.I;rev=lambda s:int(f'{s:0{n}b}'[::-1],2);groups=defaultdict(list);tot=Counter();peak=0
    for s in I:
        if rev(s)<s:continue
        D,(m,j,ops,final)=contract(n,s);assert D==src.child(s)
        if n<=8:assert D==Source(extend(g,s)).deck()
        groups[tuple(sorted(D.items()))].append(s);peak=max(peak,m);tot.update(dict(reps=1,joint=j,updates=ops,terminal=final))
    print('P',n,'supports, ordered pairs',len(I),len(I)**2,'first-support reps, summed terminal states, joint terms, updates',tot,'peak per sweep',peak,'child deck classes',len(groups),flush=True)
    for group in groups.values():
        if len(group)>1:print('merged S reps',group,flush=True);break

if __name__=='__main__':
    for n in [5,8,12]:audit(n)
