"""Same seven-site panel and balance criterion, after peeling compulsory cover
terms. Optional further reduction drops implied pair obligations, and merges
identical residual choices: all nonempty subsets of duplicates have weight -1."""
from ramsey_balanced_overlap_audit import bits,split,table,subs,sieve,solve
from collections import Counter
from functools import reduce
from itertools import combinations
from math import prod
from operator import or_

def peel(T,logical):
    sign=1
    while T:
        U=reduce(or_,T,0);cols={p:sum(1<<i for i,t in enumerate(T) if t&p) for p in bits(U)}
        forced=reduce(or_,(v for v in cols.values() if v.bit_count()==1),0)
        keep=U
        if logical:
            # Hitting the smaller incidence set implies hitting the larger one.
            keep=sum(p for p,v in cols.items() if not any(d!=p and u&v==u and (u!=v or d<p) for d,u in cols.items()))
        if forced:
            keep &= ~reduce(or_,(t for i,t in enumerate(T) if forced>>i&1),0);sign*=(-1)**forced.bit_count()
        new=[t&keep for i,t in enumerate(T) if not forced>>i&1]
        if 0 in new:return 0,[]
        if logical:new=sorted(set(new))
        if new==T:return sign,T
        T=new
    return sign,T

def audit(P,orbits,weights):
    cl=[sum(1<<P.index(e) for e in combinations(t,2)) for t in combinations(range(7),3)];stats=Counter();hard=[]
    for G,w in weights.items():
        if sieve(G,cl)!='survives':continue
        T=[t for t in cl if G&t==t];original=split(T)
        for logical in [False,True]:
            sign,R=peel(T,logical);assert sign*table(R,0)[0]==w
            cut=split(R) if sign and R else None
            if cut:
                B,parts=cut;tabs=[table(p,B) for p in parts];assert sign*sum((-1)**(B^s).bit_count()*prod(t[s] for t in tabs) for s in subs(B))==w
            if w or original:continue
            result='toggle' if not sign else 'no cut' if not cut else str(cut[0].bit_count());stats[logical,result]+=1
            if logical and result=='no cut':hard.append((len(T),len(R),G.bit_count(),[P[i] for i in range(len(P)) if G>>i&1]))
    print(stats);print('hard cases',len(hard),'smallest',min(hard,default=None))
if __name__=='__main__':solve(7,3,4,audit)
