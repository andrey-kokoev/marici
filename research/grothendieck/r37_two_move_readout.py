"""Frozen two-move test: overlap forbids a link; missed old five forbids a nonlink.
Holdout: record 1, first two sites deleted; all legal one-pair flips retaining the same nonempty first-support family. No descendant in prediction. Enumerate children only to check outputs."""
from itertools import combinations,product
from collections import Counter
from r37_future_equivalence import SRC,decode,induce,independent_sets,options,future

def profile(a,L):
    F=[x for x in independent_sets(a) if x.bit_count()==5]
    return {(s,t,b) for s,t in product(L,repeat=2) for b in (0,1) if (not(s&t) if b else all((s|t)&x for x in F))}
def score(a,L):return {(s,m%2**20,m>>20) for s,opts in future(a,L).items() for m in opts}
def example(n,ds,e):
    G=decode(SRC.read_text().splitlines()[n]);V=[i for i in range(22) if i not in ds];a=induce(G,V);b=a.copy();i,j=map(V.index,e);b[i]^=1<<j;b[j]^=1<<i;L=options(a);assert L==options(b);A,B=profile(a,L),profile(b,L);assert A==score(a,L) and B==score(b,L);show=lambda m:[x for k,x in enumerate(V) if m>>k&1];print('control',ds,e,len(A),len(B))
    if A-B:
        F=[x for x in independent_sets(b) if x.bit_count()==5]
        for u in sorted(L):print('support',show(u))
        for s,t,k in sorted(A-B):print('lost',show(s),show(t),'link',k,'common',show(s&t),'miss',show(next(x for x in F if not (s|t)&x)))
if __name__=='__main__':
    example(0,(0,3),(1,2));example(0,(0,14),(9,20))
    G=decode(SRC.read_text().splitlines()[1]);V=list(range(2,22));a=induce(G,V);L=options(a);A=profile(a,L);pred=[]
    for i,j in combinations(range(20),2):
        b=a.copy();b[i]^=1<<j;b[j]^=1<<i
        if options(b)==L:pred.append(((V[i],V[j]),b,profile(b,L)))
    print('holdout predicted',[(ij,len(B),B==A) for ij,b,B in pred],flush=True)
    assert A==score(a,L)
    for _,b,B in pred:assert B==score(b,L)
    print('verified',len(pred),Counter(B==A for _,b,B in pred))
    # Second panel after the first had no eligible flip. Freeze record 2 and the first
    # ten eligible flips, in deletion/pair order, regardless of predicted outcome.
    G=decode(SRC.read_text().splitlines()[2]);panel=[]
    for deleted in combinations(range(22),2):
        V=[i for i in range(22) if i not in deleted];a=induce(G,V);L=options(a);A=profile(a,L)
        for i,j in combinations(range(20),2):
            b=a.copy();b[i]^=1<<j;b[j]^=1<<i
            if options(b)==L:panel.append((deleted,(V[i],V[j]),a,b,L,A,profile(b,L)))
            if len(panel)==10:break
        if len(panel)==10:break
    print('second panel locked',[(d,e,len(A),len(B),A==B) for d,e,_,_,_,A,B in panel],flush=True)
    assert len(panel)==10
    for _,_,a,b,L,A,B in panel:assert A==score(a,L) and B==score(b,L)
    print('second panel verified',Counter(A==B for *_,A,B in panel))
