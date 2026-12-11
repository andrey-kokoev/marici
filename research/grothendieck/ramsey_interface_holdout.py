"""Try to break the two-arm prediction on genuine one-root stay witness terms.
Diagnostic only: m varies with fixed requirement of at most one miss per test.
"""
from itertools import combinations,permutations,product
from ramsey_stay_sandwich import PARENTS,minimal,independent
from ramsey_interface_diagnostic import profile,value
from ramsey_parent_kernel_probe import canonical,extend


def linear_terms(g):
    n=len(g);full=(1<<n)-1;I=independent(g);M=[x for x in I if x.bit_count()==4]
    if not M or max(x.bit_count() for x in I)!=4:return
    rows=[s for s in I if all(s&m for m in M)];T=[x for x in I if x.bit_count()==3];Y=[x for x in I if x.bit_count()==2];seen=set()
    for x,y in product(T,Y):
        D=full^(x|y);vs=[i for i in range(n) if D>>i&1];mv=lambda t:sum(1<<i for i,j in enumerate(vs) if t>>j&1);adj=tuple(mv(g[i]) for i in vs)
        for s in rows:
            if s&y:continue
            Q=minimal([mv(z) for z in M]+[mv(z) for z in T if not s&z]);key=(adj,Q)
            if 0 in Q or key in seen:continue
            seen.add(key);yield key,(x,y,s)

def holdout():
    tables={};count=0;no_perfect=None;collision=None
    level=[()]
    for n in range(9):
        for g in level:
            for (adj,Q),ctx in linear_terms(g):
                f=profile(adj,Q);u,v,w=map(lambda m:value(f,m),(1,2,3));k=(len(adj),u,v,tuple(sorted(x.bit_count() for x in Q)));ex=(g,ctx,adj,Q,f,w);count+=1
                if w and not f[0] and no_perfect is None:no_perfect=ex
                if k in tables and tables[k][-1]!=w and collision is None:collision=k,tables[k],ex
                tables.setdefault(k,ex)
        print('through',n,'tested local terms (before cross-parent quotient)',count,'first collision',collision,'nonzero w/o perfect',no_perfect,flush=True)
        if n<8:level=sorted({canonical(extend(g,s)) for g in level for s in independent(g)})

    k,e,h=collision
    for parent,ctx,adj,Q,f,w in (e,h,no_perfect):
        I=independent(adj);raw=[sum(all(sum(bool(s&x) for s in word)>=m-1 for x in Q) for word in product(I,repeat=m)) for m in (1,2,3)]
        assert raw==[value(f,m) for m in (1,2,3)]
        singleton=[sum(all(bool(s&x)==(i!=j) for j,x in enumerate(Q)) for s in I) for i in range(len(Q))]
        print('verified m=1,2,3',raw,'exclusive single-miss counts',singleton)

if __name__=='__main__':holdout()
