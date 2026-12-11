"""Frozen transfer: one edited pair, a unique nonendpoint common stem label,
then five independent arms (one bridge), all simultaneous miss tests.
Input is only the previous order's seven adjacency masks, not any child data.
"""
import json
from pathlib import Path
from itertools import combinations
from functools import reduce
from operator import and_

def inds(N,V):
    out=[0]
    for i,b in enumerate(N):
        if V>>i&1:out += [t|1<<i for t in out if not(t&b)]
    return out

def witnesses(N,V,m,edge=0):
    T=inds(N,V);assert max(t.bit_count() for t in T)<=5
    def maximal(pool):
        hits=[]
        for f in sorted(pool,key=int.bit_count,reverse=True):
            if not any(f&h==f for h in hits):hits.append(f)
        return hits
    ordinary=maximal([f for f in T if not edge or f&edge!=edge]); bridges=maximal([f for f in T if edge and f&edge==edge]);F=ordinary+bridges
    by={g:[t for t in T if t.bit_count()==g] for g in range(2,6)}
    miss={g:[sum(1<<j for j,t in enumerate(ts) if not(t&f)) for f in F] for g,ts in by.items()}
    def extend(ix,start):
        if len(ix)==m:return [F[i] for i in ix]
        for i in range(start,len(ordinary)):
            if any(reduce(and_,(miss[g][j] for j in sub),miss[g][i]) for g in by for sub in combinations(ix,6-g)):continue
            found=extend(ix+[i],i)
            if found:return found
    if not edge:return extend([],0)
    for i in range(len(ordinary),len(F)):
        found=extend([i],0)
        if found:return found

def main():
    cores=json.loads(Path(__file__).with_name('ramsey_bound_six_four_arms.json').read_text())['cores'];V=(1<<17)-1
    first={};tot=[0,0,0];control={}
    for name,rec in cores.items():
        N=rec['masks'];counts=[0,0,0]
        for a,b in combinations(range(17),2):
            if not N[a]>>b&1:continue
            edge=1<<a|1<<b; M=N.copy();M[a]^=1<<b;M[b]^=1<<a
            stems=[t for t in inds(M,V&~(N[a]|N[b]|edge)) if t.bit_count()==4];
            if not stems:continue
            x=reduce(and_,stems)
            if x.bit_count()!=1:continue
            counts[0]+=1
            w=witnesses(M,V^x,5,edge)
            if not w:
                first.setdefault('failed',(name,a,b,x.bit_length()-1,len(stems)));continue
            counts[1]+=1;key=(name,x)
            if key not in control:control[key]=bool(witnesses(N,V^x,5))
            if not control[key]:counts[2]+=1
            labels=lambda s:[i for i in range(17) if s>>i&1];first.setdefault('legal',(name,a,b,labels(x),[labels(f) for f in w],control[key]))
            # Independent whole-child check without any destination catalogue.
            A=M.copy()+[0]*6
            for i in range(17):A[i]&=~x
            for j,f in enumerate(w,17):
                A[j]=f|1<<22;A[22]|=1<<j
                for i in labels(f):A[i]|=1<<j
            assert max(t.bit_count() for t in inds(A,((1<<23)-1)^x))==6
            assert not any(A[i]&A[j] for i,j in combinations(labels(V^x)+list(range(17,23)),2) if A[i]>>j&1)
        print(name,counts,flush=True);tot=[a+b for a,b in zip(tot,counts)]
    print('total',tot,'examples',first)
    # Stronger negative control: drop the one-bridge restriction on the failed B1 edit.
    M=cores['B1']['masks'].copy(); M[0]^=1<<8; M[8]^=1
    assert not witnesses(M,V^(1<<5),5)
    assert tot==[182,15,15]
if __name__=='__main__':main()
