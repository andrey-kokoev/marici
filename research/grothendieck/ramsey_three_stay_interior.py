"""Independent order-count check of the signed nested-template stencil.
Compare the top joint density with minus the mixed derivative of its proposed
survival polynomial, at distinct integer cuts. The proof is not interpolation.
"""
from itertools import product
from functools import lru_cache
from math import comb,factorial,prod
from fractions import Fraction
from ramsey_three_stay_strip import orders,nested


def stencil(p,q,r):
    # X (Y-X)^3 (Z-Y)^3 X^p Y^q Z^r; C=0 terms have zero density.
    for i,j in product(range(4),repeat=2):
        yield (1+p+3-i,q+i+3-j,r+j),(-1)**(i+j)*comb(3,i)*comb(3,j)


@lru_cache(None)
def density(a,b,c,cuts):
    d=a+b+c;grade,row=orders(nested(d,b+c,c));assert grade==d
    x,y,z=cuts;gaps=(x,y-x,z-y,-z);v=Fraction(0)
    for w,h in row.items():
        runs=tuple(map(len,w.split('S')));v+=h*prod(Fraction(t**k,factorial(k)) for t,k in zip(gaps,runs))
    return v


def main():
    for p,q,r in ((0,0,0),(1,0,0),(0,1,0),(0,0,1)):
        d=7+p+q+r
        for cuts in ((1,3,7),(2,5,6)):
            actual=sum(m*density(a,b,c,cuts) for (a,b,c),m in stencil(p,q,r) if c)
            expected=(-1)**(d+1)*sum(m*prod((k+1)*t**k for k,t in zip(idx,cuts)) for idx,m in stencil(p,q,r));assert actual==expected,(actual,expected)
        print('interior shift verified',p,q,r)

if __name__=='__main__':main()
