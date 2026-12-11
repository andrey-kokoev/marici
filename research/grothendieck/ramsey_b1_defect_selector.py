"""Select all one-defect arms jointly on intact B1. No call to a per-edit filler.
Ordinary arms use old independent supports. A bridge hits every newly exposed set.
"""
from itertools import combinations
from functools import reduce
from operator import and_
from pathlib import Path
import json
from ramsey_three_seven_stem_transfer import inds

def maximal(fam):
    out=[]
    for s in sorted(fam,key=int.bit_count,reverse=True):
        if not any(s&p==s for p in out):out.append(s)
    return out

def bits(s):
    while s:b=s&-s;yield b.bit_length()-1;s-=b

def solve(N):
    V=(1<<len(N))-1;old=inds(N,V);near={}
    for a,b in combinations(bits(V),2):
        if N[a]>>b&1:
            e=1<<a|1<<b;near[e]=[e|s for s in inds(N,V&~(e|N[a]|N[b]))]
    byhole={}
    for e,ts in near.items():
        six=[t&~e for t in ts if t.bit_count()==6];x=reduce(and_,six,0 if not six else V)
        if x.bit_count()==1:byhole.setdefault(x,[]).append(e)
    found={}
    for x,es in byhole.items():
        T=[t for t in old if not t&x];F=maximal(T)
        K={e:[t for t in near[e] if not t&x] for e in es};B=[(e,b) for e in es for b in maximal(K[e])];allb=(1<<len(B))-1
        # A test carries named set, baseline load, bridge candidates it excludes.
        # Old sets: bridge adds 1 only if it misses t. New sets: bridge never adds 1.
        tests=[]
        for t in T:
            avoid=sum(1<<i for i,(e,b) in enumerate(B) if not b&t)
            tests.extend([(t,t.bit_count()+1,avoid),(t,t.bit_count(),allb)])
        for e,ts in K.items():
            bm=sum(1<<i for i,(f,b) in enumerate(B) if e==f)
            tests.extend((t,t.bit_count(),bm) for t in ts)
        demands={};miss={}
        for size in (3,4,5,6):
            rows=[(t,bm) for t,k,bm in tests if k==size and bm];demands[size]=[bm for t,bm in rows];miss[size]=[sum(1<<i for i,(t,bm) in enumerate(rows) if not t&f) for f in F]
        def add(seq,start,pool):
            if len(seq)==4:
                for i in bits(pool):
                    e,b=B[i];found.setdefault(e,(x,b,[F[j] for j in seq]))
                return
            for j in range(start,len(F)):
                remain=pool
                for k in (6,5,4,3):
                    for sub in combinations(seq,6-k):
                        denied=reduce(and_,(miss[k][h] for h in sub),miss[k][j]);
                        for h in bits(denied):
                            remain &= ~demands[k][h]
                            if not remain:break
                        if not remain:break
                    if not remain:break
                if remain:add(seq+[j],j,remain)
        add([],0,allb)
    return found
if __name__=='__main__':
    N=json.loads(Path(__file__).with_name('ramsey_bound_six_four_arms.json').read_text())['cores']['B1']['masks'];res=solve(N)
    for e,(x,b,arms) in sorted(res.items()):
        a,c=bits(e); M=N.copy();M[a]^=1<<c;M[c]^=1<<a;T=inds(M,((1<<17)-1)^x);assert max(t.bit_count() for t in T)==5 and all(s in T for s in [b]+arms) and all(t.bit_count()+sum(not s&t for s in [b]+arms)<=6 for t in T)
        print('open',list(bits(e)),'omit',list(bits(x)),'bridge',list(bits(b)),'others',[list(bits(s)) for s in arms])
