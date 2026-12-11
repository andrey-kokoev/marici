"""Closed coefficients for the shared d=0 and d=1 cover polynomials.

Three-cover counts use only the seven signed shapes on a marked cover and
multinomial counts of outside neighbor types. No catalogue is required.
Run this file to print the cubic coefficients of U_L and M_L at L=3..10.
"""
from functools import lru_cache
from math import comb, factorial, prod


def two_cover_count(n):
    if n < 3:
        return 0
    s = n-2
    return (comb(n,2)*(4**s+3**s-4*2**s+2-s)
            -3*n*comb(n-1,2)*(2**(n-3)-1))


def one_cover_weight(n):
    if n < 2:
        return 0
    return n*(4**(n-1)+3**(n-1)-2**n)-3*comb(n,2)*2**(n-2)


def two_cover_weight(n):
    if n < 4:
        return 0
    s,t=n-2,n-3
    marked=8**s+3*6**s+3*5**s-8*4**s-6*3**s+(14-5*s)*2**(s-1)
    shared=9*4**t+7*3**t-16*2**t
    return comb(n,2)*marked-n*comb(n-1,2)*shared+6*comb(n,4)*2**(n-4)


def compositions(n,k):
    if k == 1:
        yield (n,)
    else:
        for i in range(n+1):
            for tail in compositions(n-i,k-1):
                yield (i,*tail)


@lru_cache(None)
def three_cover_counts(n):
    """Return (unweighted count, independent-attachment-weighted count)."""
    if n < 3:
        return 0,0
    s=n-3
    want=tuple(factorial(i) for i in range(s+1))
    unweighted=weighted=0
    # lcm(1,...,8): there is at most one minimum cover per independent
    # choice on the marked vertices, and there are at most eight choices.
    scale=840
    for h in range(7):
        edges=[e for i,e in enumerate((3,5,6)) if h>>i&1]
        types=[x for x in range(8) if all(x&e != e for e in edges)]
        hits=[[i for i,a in enumerate(types) if a&x] for x in types]
        sizes=[x.bit_count() for x in types]
        for c in compositions(s,len(types)):
            r=[sum(c[i] for i in indexes) for indexes in hits]
            if any(found < required for found,required in zip(r,sizes)):
                continue
            q=sum(found==required for found,required in zip(r,sizes))
            count=(scale//q)*(want[s]//prod(want[i] for i in c))
            unweighted+=count
            weighted+=count*sum(1<<(s-found) for found in r)
    marked=comb(n,3)
    assert marked*unweighted%scale==marked*weighted%scale==0
    return marked*unweighted//scale,marked*weighted//scale


def cubic_pieces(L):
    m=L-2
    r=m*2**m-comb(L,2)+1
    u2=two_cover_count(m+1)-one_cover_weight(m)+r
    m2=two_cover_weight(m)-u2
    u3=three_cover_counts(m+1)[0]-m2
    m3=three_cover_counts(m)[1]-u3
    assert min(u3,m3)>=0
    return u3,m3


if __name__=='__main__':
    for L in range(3,11):
        print(L,*cubic_pieces(L))
