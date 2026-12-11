"""All-orders symbolic identity for the nested critical matrix. No graph catalogue.
Verify the coefficients of four formal exponentials with integer polynomials.
"""
from collections import Counter
from itertools import product
from math import comb, factorial
from functools import lru_cache

# d=k+4, k undistinguished all-center leaves. b=d-i,c=d-j.
# coefficient A(k+1)+B. Degenerate cells at k=0 are not needed for the claim.
TERMS=((3,4,-2,0),(3,3,2,-2),(2,4,3,0),(2,3,-3,4),
       (1,4,-1,0),(1,3,-1,-4),(1,2,4,0),(1,1,-2,2),
       (0,3,1,2),(0,2,-2,-2),(0,1,1,0))


def caps(i,j):
    leaves=[1]*i+[3]*(j-i)+[7]*(4-j)
    @lru_cache(None)
    def cap(sub,limit):
        centers=sub&7; ls=[m for h,m in enumerate(leaves,3) if sub>>h&1]
        # Put t new universal leaves in prefix. Pick which present centers to omit
        # from the cover; then all their outside neighbors must be in the cover.
        for t in range(4):
            cover=min((centers^u).bit_count()+sum(bool(m&u) for m in ls)+(t if u else 0) for u in range(8) if not u&~centers)
            if cover>limit:return t-1
        return 99
    return cap


def template(i,j):
    cap=caps(i,j);bins=Counter()
    for places in product(range(4),repeat=7):
        sub=0;limits=[];powers=[places.count(s) for s in range(4)]
        for s in range(3):
            sub|=sum(1<<v for v,p in enumerate(places) if p==s);limits.append(cap(sub,s))
        if min(limits)<0:continue
        L=max((s+1 for s,v in enumerate(limits) if v!=99),default=0)
        bins[L,tuple(limits[:L]),tuple(powers)]+=1
    out=Counter()
    for (L,limits,powers),w in bins.items():
        for extra in product(range(3),repeat=L):
            if any(sum(extra[:s+1])>v for s,v in enumerate(limits)):continue
            h=sum(extra);m=factorial(h);p=list(powers)
            for s,e in enumerate(extra):m//=factorial(e);p[s]+=e
            # outside-bin weight is -(a+b+c); expand it.
            a,b,c,e=p
            for u in range(e+1):
                for v in range(e-u+1):out[L,h,a+u,b+v,c+e-u-v]+=w*m*(-1)**e*comb(e,u)*comb(e-u,v)
    return {q:v for q,v in out.items() if v}


def main():
    out=Counter();sizes=[]
    for i,j,A,B in TERMS:
        base=template(i,j);sizes.append(len(base))
        for (L,h,*p),v in base.items():
            out[L,h,*p]+=((h+1)*A+B)*v
            for s in range(L):
                q=p.copy();q[s]+=1;out[L,h+1,*q]-=A*(h+1)*v
    bad={q:v for q,v in out.items() if v};assert not bad,list(bad.items())[:10]
    print('nonzero input monomials per template:',sizes,'residual nonzero:',len(bad))

if __name__=='__main__':main()
